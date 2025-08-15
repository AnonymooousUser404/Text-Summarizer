import io
import easyocr
import numpy as np
from PIL import Image
from fpdf import FPDF
import streamlit as st
from docx import Document
from PyPDF2 import PdfReader
from extractive_summarizer import extractive_summarize
from abstractive_summarizer import abstractive_summarize

st.title("Text Summarizer")

# Add method selection
summarization_method = st.selectbox(
    "Choose the summarization method",
    ["Abstractive (BART)", "Extractive (TF-IDF)"],
    help = "Abstractive: Generates new text.  Extractive: Selects important sentences."
)

uploaded_file = st.file_uploader("Upload a file", type=["pdf", "docx", "txt", "jpg", "jpeg", "png", "webp", "bmp", "tiff", "gif"])
text_input = ""

supported_image_exts = (".jpg", ".jpeg", ".png", ".webp", ".bmp", ".tiff", ".gif")

if uploaded_file:
    if uploaded_file.name.endswith(".txt"):
        text_input = uploaded_file.read().decode("utf-8")

    elif uploaded_file.name.endswith(".docx"):
        document = Document(uploaded_file)
        for paragraph in document.paragraphs:
            text_input += paragraph.text
    
    elif uploaded_file.name.endswith(".pdf"):
        pdf_reader = PdfReader(uploaded_file)
        text_input = ""
        for page in pdf_reader.pages:
            text_input += page.extract_text()
    
    elif uploaded_file.name.lower().endswith(supported_image_exts):
        try:
            image = Image.open(uploaded_file)
            image_np = np.array(image)
            reader = easyocr.Reader(['en'])
            results = reader.readtext(image_np)
            for bbox, text, prob in results:
                text_input += text + " "
        except Exception as e:
            st.error("An error occurred while processing the image. Please make sure the file is a valid image.")
    else:
        st.error(f"Please upload a valid image file. Supported extensions: {', '.join(supported_image_exts)}")

text_input = st.text_area("Enter your text here", value=text_input, height=100)
document_length = len(text_input.split())
st.write(f"Document length: {document_length} words")

# Different length controls based on method
if summarization_method == "Abstractive (BART)":
    length = st.slider("Summary Length (approx)", min_value=0.2, max_value=1.0, step=0.1, value=0.5)
else:  # Extractive
    sentences = text_input.split('.')
    num_sentences = len([s for s in sentences if s.strip()])
    max_sentences = num_sentences # Cap at 10 sentences
    length = st.slider("Number of sentences in summary", min_value=1, max_value=max_sentences, value=max(1, max_sentences//2))

# Summarize button
if st.button("Summarize"):
    if text_input.strip():
        with st.spinner("Summarizing... Please wait."):
            if summarization_method == "Abstractive (BART)":
                summary = abstractive_summarize(text_input, min_length=int(length*document_length), max_length=int(length*document_length)+150)
            else:  # Extractive
                summary = extractive_summarize(text_input, int(length))
        st.session_state['summary'] = summary
    else:
        st.warning("Please enter some text to summarize")

# Show summary and download options if summary exists in session state
summary = st.session_state.get('summary', None)
if summary:
    st.text_area("Summary", value=summary, height=200)
    st.write(f"Summary length: {len(summary.split())} words")

    file_type = st.selectbox(
        "Select file format to download summary:",
        (".txt", ".pdf", ".docx")
    )

    if file_type == ".txt":
        data = summary
        mime = "text/plain"
        file_name = "summary.txt"
    elif file_type == ".pdf":
        pdf = FPDF()
        pdf.add_page()
        pdf.set_auto_page_break(auto=True, margin=15)
        pdf.set_font("Arial", size=12)
        for line in summary.split('\n'):
            pdf.multi_cell(0, 10, line)
        data = pdf.output(dest='S')
        if isinstance(data, str):
            data = data.encode('latin1')
        elif isinstance(data, bytearray):
            data = bytes(data)
        mime = "application/pdf"
        file_name = "summary.pdf"
    elif file_type == ".docx":
        doc = Document()
        doc.add_paragraph(summary)
        buffer = io.BytesIO()
        doc.save(buffer)
        data = buffer.getvalue()
        mime = "application/vnd.openxmlformats-officedocument.wordprocessingml.document"
        file_name = "summary.docx"

    st.download_button(
        label=f"Download Summary as {file_type}",
        data=data,
        file_name=file_name,
        mime=mime
    )


