from flask import Flask, request, jsonify
from flask_cors import CORS
import joblib, re, nltk
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
import contractions

nltk.download('stopwords', quiet=True)
nltk.download('wordnet',   quiet=True)
nltk.download('omw-1.4',   quiet=True)

app    = Flask(__name__)
CORS(app)

tfidf   = joblib.load('tfidf.pkl')
model   = joblib.load('mental_health_model.pkl')
encoder = joblib.load('label_encoder.pkl')

lemmatizer = WordNetLemmatizer()
stop_words  = set(stopwords.words('english'))
negations   = {'no','not','nor','never','cannot',"can't","won't","don't","didn't","isn't","wasn't","wouldn't","shouldn't","couldn't"}
stop_words  = stop_words - negations

def preprocess(text):
    if not isinstance(text, str):
        return ''
    text = contractions.fix(text)
    text = text.lower()
    text = re.sub(r'http\S+|www\.\S+', '', text)
    text = re.sub(r'@\w+|#\w+', '', text)
    text = re.sub(r'\b(not|no|never|cannot)\s+(\w+)', r'\1_\2', text)
    text = re.sub(r'[^a-z\s_]', '', text)
    text = re.sub(r'\s+', ' ', text).strip()
    tokens = [lemmatizer.lemmatize(w) for w in text.split() if w not in stop_words and len(w) > 2]
    return ' '.join(tokens)

@app.route('/', methods=['GET'])
def home():
    return jsonify({'status': 'ok', 'message': 'API is running!'})

@app.route('/predict', methods=['POST'])
def predict():
    data = request.get_json()
    if not data or 'text' not in data:
        return jsonify({'error': 'Provide a text field'}), 400
    text = data['text'].strip()
    if not text:
        return jsonify({'error': 'Text is empty'}), 400

    cleaned   = preprocess(text)
    vec       = tfidf.transform([cleaned])
    label_idx = model.predict(vec)[0]
    label     = encoder.inverse_transform([label_idx])[0]

    try:
        proba      = model.predict_proba(vec)[0]
        confidence = round(float(max(proba)) * 100, 2)
        all_scores = {cls: round(float(p)*100, 2) for cls, p in zip(encoder.classes_, proba)}
    except:
        confidence = None
        all_scores = {}

    return jsonify({'prediction': label, 'confidence': confidence, 'all_scores': all_scores})

if __name__ == '__main__':
    app.run(debug=False, port=5000)
