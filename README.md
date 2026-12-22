 # CodeAlpha_LanguageTranslator

A Streamlit language translator built for the CodeAlpha AI internship (Task 1).

## Features
- Translation between many languages, with auto-detect
- Swap, copy and text-to-speech
- Fallbacks if Google Translate fails: an alternate Google server, then MyMemory

## Run
```
pip install -r requirements.txt
streamlit run translator.py
```

## Screenshot
![Translator](screenshots/translate.png)

## Limitations
- Needs an internet connection
- MyMemory results can be inaccurate, and it can't auto-detect
- Some languages, such as Odia, have no text-to-speech