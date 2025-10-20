# 03_NLP_Applications/utilities.py
# NOTE: Requires: pip install translate textblob

# --- Machine Translation ---
print("--- Machine Translation Utility ---")
try:
    from translate import Translator
    translator = Translator(to_lang='es')
    text = 'Hello, how are you?'
    translation = translator.translate(text)
    print(f'Original Text: {text}')
    print(f'Translated Text (Spanish): {translation}')
except ImportError:
    print("Skipping translation: 'translate' library not installed.")
except Exception as e:
    print(f"Translation failed (Check API/Internet): {e}")

print("-" * 30)

# --- Spell Check ---
print("--- Spell Check Utility ---")
try:
    from textblob import TextBlob
    text = 'I love progamming and machine learnig.'
    blob = TextBlob(text)
    corrected_text = blob.correct()
    print('Original Text:', text)
    print('Corrected Text:', corrected_text)
except ImportError:
    print("Skipping spell check: 'textblob' library not installed.")