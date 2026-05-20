# 🧠 Mental Health Text Classification

An AI-powered web application that classifies text into mental health categories using Natural Language Processing and Machine Learning.

## 📋 Categories

| Category | Emoji | Description |
|----------|-------|-------------|
| Depression | 🌧️ | Indicators of depressive states |
| Anxiety | 🌪️ | Signs of anxiety-related content |
| Stress | ⚡ | Stress-related expressions |
| Suicidal | 🆘 | Critical risk indicators |
| Normal | ✨ | No mental health concerns detected |

## 🏗️ Architecture

```
User Input → Streamlit Frontend → Flask REST API → ML Pipeline → Results
                                        ↓
                              Text Preprocessing
                              (Contractions, Lemmatization,
                               Negation Handling, Stopwords)
                                        ↓
                              TF-IDF Vectorization → Model Prediction
```

## 🚀 Getting Started

### Prerequisites
- Python 3.9+
- pip

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/Eyadthecoder/mental_health_classification.model.git
   cd mental_health_classification.model
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Download model files**  
   You need the following `.pkl` files in the project root (not included in the repo due to size):
   - `mental_health_model.pkl` — Trained classification model
   - `tfidf.pkl` — TF-IDF vectorizer
   - `label_encoder.pkl` — Label encoder

### Running the Application

1. **Start the Flask backend** (Terminal 1)
   ```bash
   python flask_backend.py
   ```
   The API will run on `http://127.0.0.1:5000`

2. **Start the Streamlit frontend** (Terminal 2)
   ```bash
   streamlit run streamlit_app.py
   ```
   The UI will open at `http://localhost:8501`

## 📁 Project Structure

```
├── flask_backend.py     # Flask REST API with ML prediction endpoint
├── streamlit_app.py     # Premium Streamlit UI with glassmorphism design
├── app.py               # Alternative Streamlit frontend
├── requirements.txt     # Python dependencies
├── .gitignore           # Git ignore rules
└── README.md            # This file
```

## 🔌 API Reference

### `POST /predict`

**Request:**
```json
{
  "text": "I've been feeling extremely overwhelmed lately..."
}
```

**Response:**
```json
{
  "prediction": "Stress",
  "confidence": 87.34,
  "all_scores": {
    "Depression": 5.12,
    "Anxiety": 4.21,
    "Stress": 87.34,
    "Suicidal": 1.02,
    "Normal": 2.31
  }
}
```

## 🛠️ Tech Stack

- **Backend:** Flask, scikit-learn, NLTK, joblib
- **Frontend:** Streamlit with custom CSS (glassmorphism design)
- **ML:** TF-IDF + Classification Model
- **NLP:** NLTK lemmatization, contraction expansion, negation handling

## ⚠️ Disclaimer

This tool is for **educational and research purposes only**. It is **not a substitute** for professional mental health diagnosis or treatment. If you or someone you know is struggling, please reach out to a mental health professional or crisis helpline.

## 📄 License

This project is open source and available under the [MIT License](LICENSE).
