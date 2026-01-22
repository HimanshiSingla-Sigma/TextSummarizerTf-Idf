---

# 📝 TF–IDF Text Summarizer using NLP

## 📌 Project Overview

This project is a **Text Summarization system** built using **Natural Language Processing (NLP)** techniques.
It generates a concise summary from a large input text using the **TF–IDF (Term Frequency–Inverse Document Frequency)** approach.

The goal of this project is to demonstrate how traditional NLP techniques like TF–IDF can be effectively used for **extractive text summarization**.

---

## 🚀 Features

* Text preprocessing (cleaning, tokenization, stopword removal)
* Feature extraction using **TF–IDF**
* Sentence-level scoring and ranking
* User-defined number of summary sentences
* Simple and easy-to-understand implementation
* Web interface using **Flask**

---

## 🧠 Concepts Used

* Natural Language Processing (NLP)
* TF–IDF Vectorization
* Sentence Tokenization
* Extractive Text Summarization
* Information Retrieval Concepts

---

## 🛠️ Tech Stack

* **Programming Language:** Python
* **Libraries:**

  * `numpy`
  * `nltk`
  * `scikit-learn`
  * `re`
  * `flask`

---

## 🧹 Text Preprocessing Steps

1. Split text into sentences
2. Remove special characters and numbers
3. Convert text to lowercase
4. Tokenize words
5. Remove stopwords

---

## 📊 Feature Extraction – TF–IDF

* Converts sentences into numerical vectors
* Assigns higher weight to important words
* Reduces the importance of frequently occurring words
* Helps identify the most informative sentences

Example:

```
Sentence: "Artificial Intelligence is transforming technology"
TF–IDF Vector: [0.32, 0.58, 0.41, ...]
```

---

## 🤖 Summarization Logic

* All sentences are vectorized using TF–IDF
* TF–IDF scores of words are summed for each sentence
* Sentences with the highest scores are selected
* Selected sentences are ordered to form the final summary

---

## 📈 Output

* Concise and meaningful summary
* Length controlled by the user
* Preserves important information from the original text

---

## 🧪 How to Run the Project

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/your-username/tfidf-text-summarizer.git
cd tfidf-text-summarizer
```

### Run the Application

```bash
python application.py
```

Open your browser and go to:

```
http://127.0.0.1:5001/
```

---

## 📝 Example Output

| Input Text           | Summary                  |
| -------------------- | ------------------------ |
| Long paragraph on AI | Short summarized version |

---

## ⚠️ Limitations

* Extractive summarization only (no paraphrasing)
* Does not understand deep context or semantics
* Performance depends on text quality and length

---

## 🔮 Future Improvements

* Use **BERT / Transformer-based summarization**
* Add **file upload (PDF / TXT)** support
* Highlight key sentences in the UI
* Add summary confidence score

---

## 📚 Learning Outcome

* Understanding extractive summarization
* Practical use of TF–IDF in NLP
* Sentence ranking and scoring techniques
* Building NLP-powered web applications

---

## 👩‍💻 Author

**Himanshi Singla**
📌 AI and ML Engineer and Researcher
