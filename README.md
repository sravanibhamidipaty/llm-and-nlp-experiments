# 🧠 llm-and-nlp-experiments

This repository showcases **foundational and core Natural Language Processing (NLP)** and **Machine Learning (ML)** techniques that serve as a stepping stone toward understanding **Large Language Models (LLMs)** and **Generative AI** systems.

The projects demonstrate essential concepts such as:
* **Text Pre-processing:** Tokenization and N-Gram modeling using NLTK.  
* **Classical ML for Text:** Text classification and sentiment analysis using Naive Bayes in scikit-learn.  
* **Applied NLP Utilities:** Real-world tools for machine translation and spell checking.

---

## 📁 Project Modules

| Module | Description | Key Libraries |
| :--- | :--- | :--- |
| **01_Foundational_NLP** | Demonstrates how text is tokenized and represented as N-Grams — the building blocks for understanding word sequences and language modeling. | `nltk` |
| **02_Text_Classification** | Implements Naive Bayes classifiers to categorize text (e.g., tech vs. non-tech) and perform sentiment analysis on movie reviews. | `scikit-learn` |
| **03_NLP_Applications** | Showcases practical NLP applications, including machine translation (English → Spanish) and spell correction using `TextBlob`. | `translate`, `textblob` |

---

## 🧩 Learning Outcomes

By completing these modules, you’ll:
- Understand the foundational preprocessing steps behind LLMs.
- See how classical algorithms like Naive Bayes still play a role in text classification.
- Explore applied NLP tools for everyday language understanding tasks.

---

## ⚙️ Setup

Install dependencies:
```bash
pip install nltk scikit-learn textblob translate
```

Optional (for NLTK tokenization):
```python
import nltk
nltk.download('punkt')
```

---

## ▶️ How to Run

Each module can be executed independently:

```bash
# Run tokenization and n-gram examples
python 01_Foundational_NLP/tokens_and_ngrams.py

# Run text classification and sentiment analysis
python 02_Text_Classification/naive_bayes_classifier.py

# Run NLP utilities (translation and spell-check)
python 03_NLP_Applications/utilities.py
```

---

## 🧾 Example Outputs

**Tokenization & N-Grams**
```
--- 03. Tokenization ---
Tokens for "I love programming!": ['I', 'love', 'programming', '!']
--- N-Grams Model ---
Unigrams: [('I',), ('am',), ('learning',), ('NLP', ...)]
```

**Text Classification**
```
--- Foundational Text Classification: Tech vs. Non-Tech ---
Text Classification Accuracy: 1.00
------------------------------
--- Final Challenge: Sentiment Analysis ---
Movie Sentiment Accuracy: 1.00
Good vibes. Book the ticket!
```

**NLP Utilities**
```
--- Machine Translation Utility ---
Original Text: Hello, how are you?
Translated Text (Spanish): Hola, ¿cómo estás?

--- Spell Check Utility ---
Original Text: I love progamming and machine learnig.
Corrected Text: I love programming and machine learning.
```

---

## 🌟 Summary

This project bridges **classical NLP foundations** and **modern AI concepts**, showing how simple yet powerful text-based techniques underpin today’s LLMs and generative AI systems.

---
