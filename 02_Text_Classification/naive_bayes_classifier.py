# 02_Text_Classification/naive_bayes_classifier.py
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

# --- Foundational Text Classification: Tech vs. Non-Tech ---
print("--- Foundational Text Classification: Tech vs. Non-Tech ---")

# Expanded Data Set (more balanced examples)
texts = [
    # Tech
    "Python is essential for coding.",
    "I love machine learning models.",
    "The cloud platform is running slow.",
    "Data structures are complex.",
    "My laptop needs a software update.",
    "AI is the future of computing.",
    "JavaScript frameworks evolve quickly.",
    "Deep learning requires large datasets.",

    # Non-Tech
    "The cat is sleeping on the sofa.",
    "I enjoy cooking for my family.",
    "What a beautiful sunny day today!",
    "Reading books is a relaxing hobby.",
    "Hiking in the mountains is a great way to unwind.",
    "I went to the gym this morning.",
    "My dog loves playing fetch in the park.",
    "The dinner last night was delicious."
]
labels = ['tech'] * 8 + ['non-tech'] * 8

# TF-IDF for better word weighting
vectorizer = TfidfVectorizer(stop_words='english')
x = vectorizer.fit_transform(texts)

x_train, x_test, y_train, y_test = train_test_split(
    x, labels, test_size=0.25, random_state=42, stratify=labels
)

model = MultinomialNB()
model.fit(x_train, y_train)

y_pred = model.predict(x_test)
accuracy = accuracy_score(y_test, y_pred)
print(f"Text Classification Accuracy: {accuracy:.2f}")
print("-" * 30)

# --- Final Challenge: Movie Vibes Sentiment Analysis ---
print("--- Final Challenge: Sentiment Analysis ---")

reviews = [
    "This movie was fantastic! A must-watch.",         # positive
    "I didn't enjoy this movie at all.",               # negative
    "Amazing storyline and great acting!",             # positive
    "The plot was dull and predictable.",              # negative
    "Loved the cinematography! Highly recommended.",   # positive
    "The characters were lifeless and unconvincing.",  # negative
    "An inspiring and emotional journey!",             # positive
    "Terrible pacing and weak dialogue.",              # negative
    "One of the best films I've seen this year!",      # positive
    "Not worth the hype. Disappointing experience."    # negative
]
labels_movie = [
    "positive", "negative", "positive", "negative", "positive",
    "negative", "positive", "negative", "positive", "negative"
]

vectorizer_movie = TfidfVectorizer(stop_words='english')
x_movie = vectorizer_movie.fit_transform(reviews)

x_train_m, x_test_m, y_train_m, y_test_m = train_test_split(
    x_movie, labels_movie, test_size=0.3, random_state=42, stratify=labels_movie
)

model_movie = MultinomialNB()
model_movie.fit(x_train_m, y_train_m)

y_pred_m = model_movie.predict(x_test_m)
accuracy_m = accuracy_score(y_test_m, y_pred_m)
print(f"Movie Sentiment Accuracy: {accuracy_m:.2f}")

# Interpret Results
if accuracy_m > 0.8:
    print("Good vibes. Book the ticket!")
else:
    print(f"The current accuracy is {accuracy_m:.2f}. It needs more work, since the target accuracy threshold is over 0.8.")
