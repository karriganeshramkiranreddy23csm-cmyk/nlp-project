# 🚀 Advanced NLP Text Preprocessing Suite

A comprehensive, high-performance, and modular full-stack application designed for robust text normalization and linguistic structuring. This suite provides a production-ready pipeline to transform raw, noisy text into clean, structured data suitable for machine learning, sentiment analysis, and other downstream NLP tasks.

## 🌟 Overview

The **NLP Preprocessing Suite** bridges the gap between raw textual data and structured linguistic units. Built on top of the industry-standard `spaCy` library, it offers a multi-stage pipeline that handles everything from basic normalization to advanced lemmatization and emoji processing.

Whether you are a developer looking for a clean API to integrate into your workflow or a researcher needing a quick way to visualize text cleaning, this tool provides a beautiful, reactive web interface and a flexible Python API.

---

## ✨ Key Features

### 🛠️ Core Processing Pipeline
- **Linguistic Precision**: Powered by `spaCy`'s `en_core_web_sm` model for state-of-the-art tokenization.
- **Normalization**: Configurable lowercasing and whitespace collapsing.
- **Stopword Removal**: Intelligent stripping of common functional words with support for custom stopword sets.
- **Lemmatization**: Reducing words to their dictionary base forms (e.g., "running" → "run").
- **Noise Reduction**: Optional removal of punctuation and numerical data.
- **Emoji Handling**: Three modes for handling emojis—Remove, Keep, or Demojize (converting `😊` to `:smiling_face:`).

### 🖥️ Modern Web Interface
- **Glassmorphic Design**: A premium, dark-mode dashboard with vibrant gradients and smooth animations.
- **Real-time Interaction**: Asynchronous processing with clear loading states and reactive UI updates.
- **Structural Visualization**: Distinct views for sentence segmentation and token breakdowns.

### 🔌 Developer Experience
- **FastAPI Backend**: High-performance, asynchronous REST API with automatic documentation.
- **Modular Architecture**: Clean separation between the core logic, backend server, and frontend assets.
- **CLI Utilities**: Dedicated example scripts for batch processing and edge-case testing.

---

## 🏗️ Project Structure

```text
.
├── app.py              # FastAPI backend server
├── pipeline.py         # Core TextPreprocessor logic
├── example.py          # CLI demonstration script
├── requirements.txt    # Project dependencies
├── README.md           # Documentation
└── static/             # Frontend assets
    ├── index.html      # UI structure
    ├── style.css       # Premium styling
    └── script.js       # Reactive frontend logic
```

---

## 🚀 Getting Started

### Prerequisites
- Python 3.8 or higher.
- `pip` package manager.

### 1. Clone & Setup
First, prepare your environment and install the necessary libraries:
```powershell
pip install -r requirements.txt
```

### 2. Download NLP Model
The pipeline requires a spaCy language model. If not present, the code will attempt to download it automatically, but you can pre-install it:
```powershell
python -m spacy download en_core_web_sm
```

### 3. Launch the Application
Start the FastAPI server:
```powershell
python app.py
```
Wait for the logs to indicate that the server is running. You can then access the web interface at:
**`http://127.0.0.1:8000`**

### 4. CLI Usage
For testing the pipeline directly in your terminal:
```powershell
python example.py
```

---

## 📡 API Documentation

### POST `/api/process`
Processes a single string of text according to the provided configuration.

**Request Body (JSON):**
```json
{
  "text": "Your raw text here...",
  "lowercase": true,
  "remove_punctuation": true,
  "remove_stopwords": true,
  "remove_numbers": false,
  "lemmatize": true,
  "handle_emojis": "remove"
}
```

**Response (JSON):**
```json
{
  "status": "success",
  "data": {
    "original": "...",
    "sentences": ["sentence 1", "sentence 2"],
    "tokens": [["token1", "token2"], ["token3"]]
  }
}
```

---

## 🛠️ Configuration Options

| Option | Type | Default | Description |
| :--- | :--- | :--- | :--- |
| `lowercase` | `bool` | `true` | Convert all text to lowercase. |
| `remove_punctuation` | `bool` | `true` | Strip punctuation marks. |
| `remove_stopwords` | `bool` | `true` | Remove common words (the, is, at, etc.). |
| `remove_numbers` | `bool` | `false` | Strip numerical characters and digits. |
| `lemmatize` | `bool` | `true` | Use base forms of words. |
| `handle_emojis` | `str` | `"remove"` | Options: `"remove"`, `"keep"`, `"demojize"`. |

---

## 🧪 Testing and Verification
The core logic resides in `pipeline.py`. To verify changes or updates:
1. Run `python example.py` to see the output for various edge cases (emojis, abbreviations, long text).
2. Use the Swagger documentation at `http://127.0.0.1:8000/docs` to test the API endpoints interactively.

---
*Developed for excellence in NLP data preparation.*
