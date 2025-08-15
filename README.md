# Text Summarizer

A powerful and versatile text summarization application built with Streamlit that supports both abstractive and extractive summarization methods. The app can process various file formats including PDFs, Word documents, text files, and images (with OCR capabilities).

## 🚀 Features

### **Dual Summarization Methods**
- **Abstractive Summarization (BART)**: Uses the BART-large-CNN model to generate new, coherent summaries
- **Extractive Summarization (TF-IDF)**: Selects and ranks the most important sentences using TF-IDF scoring

### **Multi-Format File Support**
- **Documents**: PDF, DOCX, TXT
- **Images**: JPG, JPEG, PNG, WEBP, BMP, TIFF, GIF (with OCR text extraction)
- **Direct Text Input**: Manual text entry

### **Smart Processing**
- Automatic text extraction from various file formats
- OCR (Optical Character Recognition) for image files
- Intelligent sentence and word tokenization
- POS (Part-of-Speech) tagging for better sentence scoring

### **Export Options**
- Download summaries in multiple formats: TXT, PDF, DOCX
- Customizable summary length controls
- Real-time word count tracking

## 🛠️ Installation

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Setup Instructions

1. **Clone or download the project**
   ```bash
   # If you have the project files, navigate to the project directory
   cd "Text Summarizer"
   ```

2. **Install required dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Download NLTK data** (required for extractive summarization)
   ```python
   python -c "import nltk; nltk.download('punkt'); nltk.download('stopwords'); nltk.download('wordnet'); nltk.download('averaged_perceptron_tagger')"
   ```

## 🚀 Usage

### Running the Application

1. **Start the Streamlit app**
   ```bash
   streamlit run app.py
   ```

2. **Open your web browser** and navigate to the displayed URL (usually `http://localhost:8501`)

### How to Use

1. **Choose Summarization Method**
   - **Abstractive (BART)**: For generating new, coherent summaries
   - **Extractive (TF-IDF)**: For selecting important sentences

2. **Input Your Text**
   - Upload a file (PDF, DOCX, TXT, or image)
   - Or type/paste text directly into the text area

3. **Adjust Summary Length**
   - **Abstractive**: Use the slider to set approximate summary length (20%-100% of original)
   - **Extractive**: Choose the number of sentences to include

4. **Generate Summary**
   - Click the "Summarize" button
   - Wait for processing to complete

5. **Download Results**
   - Choose your preferred format (TXT, PDF, or DOCX)
   - Click the download button

## 🔧 Technical Details

### **Abstractive Summarization**
- **Model**: BART-large-CNN (fine-tuned for summarization)
- **Features**: 
  - Generates new, coherent text
  - Configurable length constraints
  - Beam search with early stopping
  - No-repeat n-gram prevention

### **Extractive Summarization**
- **Algorithm**: TF-IDF (Term Frequency-Inverse Document Frequency)
- **Features**:
  - POS tagging for noun/verb identification
  - Stop word removal
  - Lemmatization
  - Sentence scoring and ranking

### **File Processing**
- **PDF**: PyPDF2 for text extraction
- **DOCX**: python-docx for Word document processing
- **Images**: EasyOCR for text recognition
- **Text**: Direct UTF-8 processing

## 📁 Project Structure

```
Text Summarizer/
├── app.py                      # Main Streamlit application
├── abstractive_summarizer.py   # BART-based summarization
├── extractive_summarizer.py    # TF-IDF-based summarization
├── requirements.txt            # Python dependencies
├── models/                     # Pre-trained BART model
│   └── bart-large-cnn/        # Model files and configuration
└── README.md                  # This file
```

## 📋 Dependencies

- **Streamlit**: Web application framework
- **Transformers**: Hugging Face transformers library for BART model
- **PyTorch**: Deep learning framework
- **NLTK**: Natural language processing toolkit
- **EasyOCR**: Optical character recognition
- **Pillow**: Image processing
- **PyPDF2**: PDF text extraction
- **python-docx**: Word document processing
- **FPDF**: PDF generation
- **NumPy**: Numerical computing
- **scikit-learn**: Machine learning utilities

## 🔍 Supported File Formats

| Format | Extension | Processing Method |
|--------|-----------|-------------------|
| PDF | `.pdf` | PyPDF2 text extraction |
| Word Document | `.docx` | python-docx processing |
| Text File | `.txt` | Direct UTF-8 reading |
| Images | `.jpg`, `.jpeg`, `.png`, `.webp`, `.bmp`, `.tiff`, `.gif` | EasyOCR text recognition |

## ⚠️ Important Notes

- **Model Size**: The BART model is approximately 1.6GB and will be downloaded on first use
- **Processing Time**: Abstractive summarization may take longer for large documents
- **Memory Usage**: Large documents may require significant RAM
- **Image Quality**: OCR accuracy depends on image quality and text clarity

## 🐛 Troubleshooting

### Common Issues

1. **NLTK Data Not Found**
   ```bash
   python -c "import nltk; nltk.download('all')"
   ```

2. **Model Download Issues**
   - Ensure stable internet connection
   - Check available disk space (at least 2GB free)

3. **Memory Errors**
   - Close other applications
   - Process smaller documents
   - Restart the application

4. **OCR Failures**
   - Use higher quality images
   - Ensure text is clearly visible
   - Try different image formats

## 🤝 Contributing

Feel free to submit issues, feature requests, or pull requests to improve the application.

## 📄 License

This project is open source and available under the MIT License.

## 🙏 Acknowledgments

- **Hugging Face** for the BART model and transformers library
- **Streamlit** for the web application framework
- **NLTK** for natural language processing tools
- **EasyOCR** for optical character recognition capabilities

---

**Happy Summarizing! 📚✂️**
