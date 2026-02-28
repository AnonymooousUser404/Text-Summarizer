<h1 align="center">
  🧠 Intelligent Text Summarizer
</h1>

<p align="center">
  <strong>A production-ready NLP application combining a fine-tuned Transformer model with a hand-crafted TF-IDF engine — wrapped in a polished multi-format web interface.</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.8%2B-blue?style=for-the-badge&logo=python" />
  <img src="https://img.shields.io/badge/Streamlit-Web%20App-FF4B4B?style=for-the-badge&logo=streamlit" />
  <img src="https://img.shields.io/badge/HuggingFace-BART--large--CNN-FFD21E?style=for-the-badge&logo=huggingface" />
  <img src="https://img.shields.io/badge/NLP-TF--IDF%20%7C%20POS%20%7C%20Lemmatization-green?style=for-the-badge" />
  <img src="https://img.shields.io/badge/OCR-EasyOCR-orange?style=for-the-badge" />
</p>

---

## 🎯 What This Project Demonstrates

This is not a tutorial follow-along. Every core algorithm was **built from scratch** and every integration was reasoned through independently. Below is a precise breakdown of what was implemented and why it matters.

---

## ✨ Key Technical Highlights

### 1. 🤖 Abstractive Summarization with BART (Transformer-based)
- Integrated **`facebook/bart-large-cnn`** — a 400M-parameter seq2seq model pre-trained and fine-tuned on CNN/DailyMail
- Configured advanced **beam search** (`num_beams=4`) with `early_stopping=True` for high-quality output generation
- Applied **`no_repeat_ngram_size=3`** to prevent degenerate repetition — a key quality control used in production NLP systems
- Set `length_penalty=1.2` to nudge the model toward longer, more complete summaries
- Handled tokenizer **truncation & padding** to stay within the 1024-token BART input limit — a real edge case in production

### 2. 🔬 Extractive Summarization Engine — Built From Scratch
This is the most technically involved part of the project. The TF-IDF pipeline was **implemented manually** without relying on sklearn's `TfidfVectorizer`:

- **Term Frequency (TF)**: Computed per-word occurrence within each sentence
- **Inverse Document Frequency (IDF)**: Computed using `log10((N+1)/(df+1))` with Laplace smoothing to handle unseen words
- **POS Tagging Filter**: Only **nouns and verbs** (8 POS tags: `NN, NNS, NNP, NNPS, VB, VBD, VBG, VBN, VBP, VBZ`) contribute to the sentence score — filtering out adjectives, articles, and filler words that don't carry semantic weight
- **Lemmatization** via NLTK's `WordNetLemmatizer` to normalize word forms before scoring
- **Stop-word removal** applied at two levels: before building the word frequency table and during per-sentence scoring
- **Sentence Ranking with a Min-Heap**: Used Python's `heapq.nlargest` for efficient O(n log k) top-K sentence extraction
- **Regex text cleaning**: Stripped special characters and digits with `re.sub` before all NLP steps to avoid noise corrupting scores

### 3. 📂 Universal File Ingestion Pipeline
A single upload widget handles **10 distinct file formats** across 4 different categories:

| Category | Formats | Library Used |
|----------|---------|--------------|
| PDF | `.pdf` | `PyPDF2` — iterates all pages |
| Word Documents | `.docx` | `python-docx` — paragraph-level extraction |
| Plain Text | `.txt` | Native UTF-8 decode |
| Images | `.jpg .jpeg .png .webp .bmp .tiff .gif` | **EasyOCR** (deep-learning OCR) |

### 4. 👁️ OCR Integration (Image-to-Text)
- Integrated **EasyOCR** to extract text from images — enabling summarization of **scanned documents, screenshots, and photos of text**
- Converted PIL `Image` objects to `numpy` arrays for EasyOCR processing
- Iterated bounding-box prediction results `(bbox, text, confidence)` and concatenated extracted text spans

### 5. 📤 Multi-Format Export Engine
Users can download the generated summary in three formats — each handled by a different library:

- **`.txt`** — Direct string output with `text/plain` MIME
- **`.pdf`** — Dynamically generated PDF using `FPDF` with auto page break, line-wrapped `multi_cell`, and correct `latin-1` byte encoding
- **`.docx`** — In-memory Word document created with `python-docx`, written to a `BytesIO` buffer and streamed to the browser — **no temporary files created on disk**

### 6. 🎛️ Context-Aware UI Controls
- The slider control **changes dynamically** based on the selected method:
  - Abstractive → float ratio (0.2–1.0) → converted to `min_length` / `max_length` tokens
  - Extractive → integer sentence count (1–N) where N = actual sentence count of the input
- **Session state** (`st.session_state`) persists the summary across reruns — preventing expensive model re-inference on every widget interaction
- Live **word count** displayed for both input and output

---

## 🗂️ Project Structure

```
Text Summarizer/
├── app.py                      # Streamlit UI + file ingestion + export logic
├── abstractive_summarizer.py   # BART inference wrapper (beam search, length control)
├── extractive_summarizer.py    # Hand-built TF-IDF + POS + heapq pipeline
├── requirements.txt            # Pinned dependencies
└── models/
    └── bart-large-cnn/         # Locally stored BART model weights (~1.6 GB)
```

---

## 🚀 Getting Started

### Prerequisites
- Python 3.8+
- ~2 GB disk space for the BART model

### Installation

```bash
# 1. Clone the repository
git clone https://github.com/YOUR_USERNAME/text-summarizer.git
cd text-summarizer

# 2. Install dependencies
pip install -r requirements.txt

# 3. Download NLTK assets
python -c "import nltk; nltk.download('punkt_tab'); nltk.download('stopwords'); nltk.download('wordnet'); nltk.download('averaged_perceptron_tagger_eng')"

# 4. Launch the app
streamlit run app.py
```

The app will be available at **`http://localhost:8501`**

---

## 🧰 Full Dependency Stack

| Library | Role |
|---------|------|
| `streamlit` | Web UI framework |
| `transformers` | BART model + tokenizer (HuggingFace) |
| `torch` | PyTorch backend for BART inference |
| `nltk` | Tokenization, POS tagging, lemmatization, stopwords |
| `scikit-learn` | Supporting NLP utilities |
| `easyocr` | Deep-learning OCR for image inputs |
| `Pillow` | Image loading and preprocessing |
| `numpy` | Image-to-array conversion for EasyOCR |
| `PyPDF2` | PDF page text extraction |
| `python-docx` | DOCX reading and writing |
| `fpdf` | Runtime PDF generation |

---

## ⚠️ Notes

- The **BART model is stored locally** in `models/bart-large-cnn/` — no internet needed after setup
- Abstractive summarization is compute-heavy; a GPU will significantly speed up inference
- OCR accuracy scales with image resolution and text contrast

---

## 📄 License

MIT License — free to use, modify, and distribute.

---

<!-- <p align="center">Built with Python · NLP · Transformers · Streamlit</p> -->
<p align="center">
  Made with ❤️ . Python · NLP · Transformers · Streamlit  <br/>
  <i>If you found this useful, drop a ⭐ on the repo!</i>
</p>
