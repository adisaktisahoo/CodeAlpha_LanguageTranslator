# CodeAlpha Language Translator Specification

## 1. Project overview

Build a web-based language translation tool in Python. The user types text, selects a source and a target language, and receives the translated text on screen. This project is Task 1 of the CodeAlpha Artificial Intelligence internship.

The application demonstrates working with a translation API through a Python library, building an interactive interface with Streamlit, handling errors, and adding usability features (copy and text-to-speech).

## 2. Goals

- Let users translate text between many languages with a simple interface.
- Show the translated text clearly on screen.
- Provide a copy option and a text-to-speech option for better usability.
- Handle empty input, identical languages and network problems with clear messages.

## 3. Scope

- No user accounts, database or stored translation history.
- No API key is required. Translation uses the free Google Translate service through the `deep-translator` library.
- An internet connection is required for translation and for text-to-speech.
- Translated results are held only in Streamlit session state for the current session.

## 4. Technology

| Part | Tool |
|---|---|
| Language | Python 3.9+ |
| Interface | Streamlit |
| Translation | `deep-translator` (GoogleTranslator) |
| Fallback translation | `requests` (alternate Google server), MyMemory |
| Text-to-speech | `gTTS` (Google Text-to-Speech) |

## 5. Functional requirements

1. **Language lists:** Fill the source and target dropdowns from the languages supported by `deep-translator` (about 130). The source list also offers "Auto detect".
2. **Text input:** Provide a text area that accepts up to 5000 characters.
3. **Translate action:** When the user clicks Translate, send the text, source code and target code to the translation service and show the returned text.
4. **Validation:** Warn the user when the text box is empty or when the source and target languages are the same.
5. **Error handling:** If translation fails (for example, no internet connection), show a clear error message and keep the app running.
6. **Swap languages:** A swap button exchanges the source and target languages. It does nothing while the source is "Auto detect".
7. **Copy:** Show the translation in a box with a copy icon so it can be copied in one click.
8. **Text-to-speech:** A Listen button converts the translation to speech and plays it in the page. If the target language is not supported by gTTS (for example Odia), show a message instead of failing.
9. **Persistent result:** Keep the translation visible after other buttons are clicked.
10. **Fallback:** If Google Translate fails, try an alternate Google server, then MyMemory with an accuracy warning (not available with Auto detect).
## 6. Translation flow

```text
User text + source language + target language
   -> validate (not empty, languages differ)
   -> send to GoogleTranslator (fallback: alternate Google server, then MyMemory)
   -> receive translated text
   -> show result and copy box
   -> optional: Listen -> gTTS creates audio -> play in page
```

## 7. Project structure

```text
CodeAlpha_LanguageTranslator/
├── translator.py       # Streamlit app: UI, translation and text-to-speech
├── requirements.txt    # Python dependencies
├── README.md           # setup, usage, test results and screenshots
├── spec.md             # this specification
├── screenshots/        # screenshots of the running app
└── .gitignore
```

## 8. Setup and run

```bash
pip install -r requirements.txt
streamlit run translator.py
```

## 9. Manual review checklist

- [ ] English to Hindi translation returns correct text.
- [ ] "Auto detect" correctly handles Hindi or French input translated to English.
- [ ] The swap button exchanges the two languages.
- [ ] Empty input shows a warning.
- [ ] Choosing the same source and target language shows a warning.
- [ ] The copy icon copies the translation.
- [ ] Listen plays audio for a supported language such as Hindi.
- [ ] Listen shows a clear message for an unsupported language such as Odia.
- [ ] Turning off the internet shows a readable error and does not crash the app.
- [ ] Text longer than 5000 characters is not accepted.

## 10. Limitations

- Translation quality depends on the Google Translate service and may be imperfect for idioms or very long text.
- The free service may be rate-limited or unavailable at times.
- Text-to-speech is available for about 70 languages, not all supported for translation.

## 11. Future improvements

- Translate whole documents or files.
- Save a translation history for the session.
- Add voice input (speech to text).
- Offer an offline translation option.

## 12. CodeAlpha submission checklist

- [ ] Source code in a GitHub repository named `CodeAlpha_LanguageTranslator`.
- [ ] README with setup instructions, test results and screenshots.
- [ ] LinkedIn video explaining the project, with the repository link, tagging @CodeAlpha.
- [ ] Submission through the form shared in the WhatsApp group.
