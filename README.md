# Mango Leaf Disease Classification & Bilingual RAG Assistant

**Course:**  AIML 507  
**Group:** Group 09  
**Repository URL:** `<Insert your GitHub repository URL here>`

## Overview
This project presents an end-to-end agricultural AI system designed for Bangladesh that combines **computer vision (YOLO classification)** with a **bilingual (English & Bangla) Retrieval-Augmented Generation (RAG) assistant** powered by Qwen. Users can upload a mango leaf image to detect diseases with Grad-CAM visual explanations and receive actionable, localized remediation advice in both Bangla and English.

## Project Structure
```text
CSE506_AIML507_Group09_MangoRAG/
├── README.md
├── requirements.txt
├── .env.example
├── report/
│   ├── Group09_Report.pdf
│   └── source/
├── slides/
│   ├── Group09_Slides.pdf
│   └── Group09_Slides.pptx
├── src/
│   ├── mangoclassification-yolov8n-cls.ipynb
│   ├── mangoclassification-yolo11n-cls.ipynb
│   ├── mangoclassification-yolo26n-cls.ipynb
│   ├── mango-rag-qwen-live-demo.ipynb
│   └── mango_rag_qwen_ablation.ipynb
├── data/
│   └── mango_bangladesh_bilingual_RAG_pack.zip
├── evaluation/
│   ├── test_questions.csv
│   └── run_evaluation.py
├── results/
│   ├── Evaluation_yolo8n/
│   └── workflow_diagram.jpg
└── demo/
    ├── aug_1_20211011_133407 (Custom).jpg
    └── web_app.png
```

## Features
- **Disease Classification Benchmark:** Compares `YOLOv8n-cls`, `YOLO11n-cls`, and `YOLO26n-cls` models on mango leaf disease images.
- **Explainable AI (XAI):** Generates Grad-CAM heatmaps, confusion matrices, ROC/AUC curves, and per-class metric plots (`results/Evaluation_yolo8n/`).
- **Bilingual RAG Pipeline:** Uses a Bangladesh-specific mango agronomy knowledge base (`data/mango_bangladesh_bilingual_RAG_pack.zip`) with multilingual embeddings and Qwen LLM/VLM for Bangla & English QA.
- **Interactive Demo:** Includes a live demo notebook (`mango-rag-qwen-live-demo.ipynb`) and sample web app outputs (`demo/web_app.png`).

## Setup & Installation
1. **Clone the repository:**
   ```bash
   git clone <your-repo-url>
   cd CSE506_AIML507_Group09_MangoRAG
   ```

2. **Create and activate a virtual environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate      # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables:**
   ```bash
   cp .env.example .env
   # Open .env and fill in any required API keys (e.g., Hugging Face token)
   ```

## How to Run
- **Model Training & Evaluation:** Open and run the notebooks in `src/`:
  - `mangoclassification-yolov8n-cls.ipynb`
  - `mangoclassification-yolo11n-cls.ipynb`
  - `mangoclassification-yolo26n-cls.ipynb`
- **RAG Live Demo:** Extract `data/mango_bangladesh_bilingual_RAG_pack.zip`, then run `src/mango-rag-qwen-live-demo.ipynb`.
- **Ablation Study:** Run `src/mango_rag_qwen_ablation.ipynb` to reproduce the RAG evaluation tests.
- **Evaluation:** Refer to `evaluation/test_questions.csv` (converted from `mango_rag_QA_image_based_7tests.xlsx`).

## License & Acknowledgments
Developed as part of CSE 506 / AIML 507 course requirements.