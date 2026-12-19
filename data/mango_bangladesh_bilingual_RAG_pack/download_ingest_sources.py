#!/usr/bin/env python3
"""Download listed Bangladesh mango sources and create page-aware text chunks.

Run in Kaggle with Internet enabled:
    !pip -q install pypdf requests
    !python download_ingest_sources.py --base-json chunks_metadata_cleaned_bilingual.json

Output: bangladesh_fulltext_chunks.json and chunks_metadata_expanded.json
This script does not translate source text, infer missing OCR, or make pesticide recommendations. Extracted chunks are index_eligible=false until manually reviewed.
"""
import argparse, json, re, hashlib, time
from pathlib import Path
import requests
from pypdf import PdfReader

MANIFEST = Path(__file__).with_name('mango_bangladesh_source_manifest.json')
UA = {'User-Agent': 'Academic mango RAG corpus builder/1.0 (public research ingestion)'}

def clean_pdf_text(s):
    s = (s or '').replace('\x00',' ')
    s = re.sub(r'[ \t]+',' ',s)
    s = re.sub(r' *\n *','\n',s)
    s = re.sub(r'\n{3,}','\n\n',s)
    return s.strip()

def split_page(text, max_chars=1500, overlap=180):
    text=clean_pdf_text(text)
    if not text: return []
    paras=[p.strip() for p in re.split(r'\n\s*\n',text) if p.strip()]
    out=[]; cur=''
    for p in paras:
        if len(p)>max_chars:
            if cur: out.append(cur); cur=''
            start=0
            while start<len(p):
                end=min(len(p),start+max_chars)
                if end<len(p):
                    cut=max(p.rfind('. ',start,end),p.rfind('; ',start,end),p.rfind('। ',start,end))
                    if cut>start+max_chars//2: end=cut+1
                out.append(p[start:end].strip())
                if end>=len(p): break
                start=max(start+1,end-overlap)
        elif len(cur)+len(p)+2<=max_chars:
            cur=(cur+'\n\n'+p).strip()
        else:
            if cur: out.append(cur)
            cur=p
    if cur: out.append(cur)
    return [x for x in out if len(x)>=80]

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--base-json', default='chunks_metadata.json')
    ap.add_argument('--out-dir', default='mango_bangladesh_ingest')
    ap.add_argument('--timeout', type=int, default=60)
    args=ap.parse_args()
    outdir=Path(args.out_dir); pdfdir=outdir/'pdfs'; pdfdir.mkdir(parents=True,exist_ok=True)
    manifest=json.loads(MANIFEST.read_text(encoding='utf-8'))
    full=[]; report=[]
    for item in manifest:
        if not item.get('download_for_fulltext_ingestion'): continue
        url=item['url']; doc=item['doc_id']
        safe=re.sub(r'[^A-Za-z0-9_.-]+','_',doc)
        pdf=pdfdir/(safe+'.pdf')
        try:
            if not pdf.exists():
                r=requests.get(url,headers=UA,timeout=args.timeout,stream=True)
                r.raise_for_status()
                ctype=r.headers.get('content-type','').lower()
                if 'pdf' not in ctype and not url.lower().endswith('.pdf'):
                    # Some hosts serve PDFs with generic content-type; validate by signature below.
                    pass
                with open(pdf,'wb') as f:
                    for block in r.iter_content(1024*256):
                        if block: f.write(block)
            if pdf.read_bytes()[:4] != b'%PDF':
                raise ValueError('downloaded file does not start with %PDF; check host/URL')
            reader=PdfReader(str(pdf))
            n_before=len(full)
            for page_no,page in enumerate(reader.pages, start=1):
                txt=page.extract_text() or ''
                for j,chunk in enumerate(split_page(txt), start=1):
                    body=f'[{item["title"]} | page {page_no}]\n{chunk}'
                    digest=hashlib.sha1((doc+'|'+str(page_no)+'|'+chunk).encode('utf-8')).hexdigest()[:10]
                    flags=['fulltext_pdf_extraction; inspect OCR/layout quality']
                    if any(x in body.lower() for x in ['carbaryl','imidacloprid','chlorpyrifos','monocrotophos','benomyl','copper oxychloride','phosphide','insecticide','fungicide','spray']):
                        flags.append('chemical/input discussion; not an approved Bangladesh use instruction')
                    full.append({'chunk_id':f'{doc}_PDF_{digest}','doc_id':doc,'source':item['organization'],'source_title':item['title'],'source_url':url,'doc_type':item['source_type'],'section':'PDF full-text extraction','pages':[page_no],'text':body,'text_original':body,'country':'BD_' if item['country_scope']=='Bangladesh' else 'INT_','source_country':item['country_scope'],'target_region':'Bangladesh-specific' if item['country_scope']=='Bangladesh' else 'South Asia regional reference','source_year':item['year'],'crop':'mango','language':'en','text_bn':None,'embedding_text':body,'content_kind':'fulltext_pdf_extraction','translation_status':'not_translated','quality_flags':flags,'quality_status':'needs_pdf_extraction_review','index_eligible':False,'applicability_note':item['use_limit']})
            report.append({'doc_id':doc,'status':'ok','pages':len(reader.pages),'chunks_added':len(full)-n_before,'pdf_path':str(pdf)})
        except Exception as e:
            report.append({'doc_id':doc,'status':'failed','error':f'{type(e).__name__}: {e}'})
        time.sleep(0.3)
    (outdir/'bangladesh_fulltext_chunks.json').write_text(json.dumps(full,ensure_ascii=False,indent=2),encoding='utf-8')
    (outdir/'download_report.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
    base=Path(args.base_json)
    if not base.exists():
        base=MANIFEST.parent / args.base_json
    if base.exists():
        old=json.loads(base.read_text(encoding='utf-8'))
        seen={x['chunk_id'] for x in old}
        merged=old+[x for x in full if x['chunk_id'] not in seen]
        (outdir/'chunks_metadata_expanded.json').write_text(json.dumps(merged,ensure_ascii=False,indent=2),encoding='utf-8')
        print(f'Expanded corpus: {len(old)} base + {len(merged)-len(old)} new fulltext chunks = {len(merged)}')
    print(json.dumps(report,ensure_ascii=False,indent=2))
    print(f'Fulltext chunks saved to: {outdir}/bangladesh_fulltext_chunks.json')

if __name__=='__main__': main()
