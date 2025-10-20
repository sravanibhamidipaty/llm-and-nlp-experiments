# 01_Foundational_NLP/tokens_and_ngrams.py
import nltk
from nltk.tokenize import word_tokenize
from nltk.util import ngrams

# Download the necessary NLTK resource
try:
    nltk.download('punkt')
except:
    print("NLTK 'punkt' resource already downloaded.")

# --- Tokenization Example ---
print("--- 03. Tokenization ---")
sample_text = 'I love programming!'
tokens = word_tokenize(sample_text)
print('Tokens for "I love programming!":', tokens)
# Bonus with a quote
favorite_quote = 'Curious Thinker | AI Enthusiast | Lifelong Learner.'
quote_tokens = word_tokenize(favorite_quote)
print('Bonus Quote Tokens:', quote_tokens)

print("-" * 30)

# --- N-Grams Example ---
print("--- N-Grams Model ---")
sentence = "I am learning NLP(Natural Language Processing)"
tokens = word_tokenize(sentence)

# Unigram (n=1)
unigrams = list(ngrams(tokens, 1))
print('Unigrams:', unigrams)

# Bigram (n=2)
bigrams = list(ngrams(tokens, 2))
print('Bigrams:', bigrams)

# Trigram (n=3)
trigrams = list(ngrams(tokens, 3))
print('Trigrams:', trigrams)