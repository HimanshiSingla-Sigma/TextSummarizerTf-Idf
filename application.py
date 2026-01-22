import re
import numpy as np
import nltk
from nltk.tokenize import sent_tokenize, word_tokenize
from nltk.corpus import stopwords
from sklearn.feature_extraction.text import TfidfVectorizer
from flask import Flask, request ,render_template

nltk.download('punkt_tab')

application = Flask(__name__)

app = application

def summarize_text(text, num_sentences=3):

    sentences = sent_tokenize(text)

    def clean_sentence(sentence):
        sentence = re.sub(r'[^a-zA-Z]', ' ', sentence)
        sentence = sentence.lower()
        words = word_tokenize(sentence)
        words = [w for w in words if w not in stopwords.words('english')]
        return " ".join(words)

    clean_sentences = [clean_sentence(sent) for sent in sentences]

    vectorizer = TfidfVectorizer()
    tfidf_matrix = vectorizer.fit_transform(clean_sentences)

    sentence_scores = np.sum(tfidf_matrix.toarray(), axis=1)

    top_indices = np.argsort(sentence_scores)[-num_sentences:]
    top_indices = sorted(top_indices)

    summary = [sentences[i] for i in top_indices]

    return " ".join(summary)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/summarize",methods = ['GET','POST'])
def summarize():
    if request.method == 'GET':
        return render_template("home.html")
    else:
        text = request.form.get('text')
        sentences = int(request.form.get('sentences'))
        result = summarize_text(text,sentences)
        return render_template("home.html", result = result)

if __name__ == "__main__":
    app.run(host  = "0.0.0.0" , port = 5001, debug=True)