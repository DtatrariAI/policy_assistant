# 📘 Company Policy Assistant

Ask questions about a company policy PDF and get answers based on the document, using **Retrieval-Augmented Generation (RAG)**.

The included handbook (Nimbus Labs) is **fictional sample data**.

### UI Display
![Home screen](screenshots/pdf_rag.png)

## How it works

1. Load the PDF with `PyPDFLoader`
2. Split it into chunks (size 500, overlap 50)
3. Embed the chunks with `text-embedding-3-small` and store them in FAISS
4. Retrieve the 4 most relevant chunks for each question
5. Ask `gpt-4o-mini` to answer using only those chunks
6. Show the answer and the retrieved page numbers

## Tech stack

Python, LangChain, OpenAI, FAISS, Streamlit

## Setup

```bash
git clone https://github.com/DtatrariAI/policy_assistant.git
cd <repo-folder>
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

Create a `.env` file:

```
OPENAI_API_KEY=your_key_here
```

Run the app:

```bash
streamlit run app.py
```

## Evaluation

```bash
python eval.py
```

`eval.py` runs the questions in `cases.json` and checks each answer for expected keywords. This is a rough check, not a full accuracy measure.

| Run | Change | Pass rate |
|---|---|---|
| Baseline | chunk 500, overlap 50, k=4 | _/_ |
| Experiment | _what you changed_ | _/_ |

## Project structure

```
├── app.py                 # Streamlit UI
├── rag.py                 # RAG pipeline
├── eval.py                # Evaluation script
├── cases.json             # Test questions
├── nimbus_handbook.pdf    # Sample document
├── requirements.txt
└── screenshots/
```

## Limitations

- Works with one PDF, set in `rag.py`
- The index is rebuilt when the app restarts
- Page numbers show retrieved chunks, not necessarily the ones used in the answer
