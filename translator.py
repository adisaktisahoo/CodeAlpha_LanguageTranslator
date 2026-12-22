import io
import re

import requests
import streamlit as st
from deep_translator import GoogleTranslator, MyMemoryTranslator
from gtts import gTTS
from gtts.lang import tts_langs

st.set_page_config(page_title="Language Translator", page_icon="🌐")

MAX_CHARS = 5000
AUTO = "Auto detect"


@st.cache_data
def get_languages():
    """Returns {'English': 'en', 'Hindi': 'hi', ...} sorted by name."""
    langs = GoogleTranslator().get_supported_languages(as_dict=True)
    return {name.title(): code for name, code in sorted(langs.items())}


@st.cache_data
def get_tts_languages():
    return set(tts_langs().keys())


def split_text(text, limit=450):
    """Splits long text into chunks (translation services accept limited text per request)."""
    chunks, current = [], ""
    for sentence in re.split(r"(?<=[.!?])\s+", text.strip()):
        while len(sentence) > limit:
            if current:
                chunks.append(current)
                current = ""
            chunks.append(sentence[:limit])
            sentence = sentence[limit:]
        if len(current) + len(sentence) + 1 <= limit:
            current = f"{current} {sentence}".strip()
        else:
            if current:
                chunks.append(current)
            current = sentence
    if current:
        chunks.append(current)
    return chunks


def google_alternate(text, source_code, target_code):
    """Same Google service, different server address (often works when the first is blocked)."""
    parts = []
    for chunk in split_text(text, 1000):
        r = requests.get(
            "https://translate.googleapis.com/translate_a/single",
            params={"client": "gtx", "sl": source_code, "tl": target_code, "dt": "t", "q": chunk},
            timeout=15,
        )
        r.raise_for_status()
        parts.append("".join(piece[0] for piece in r.json()[0] if piece[0]))
    return " ".join(parts)


def translate_text(text, src, tgt):
    """Tries Google, then Google's alternate server, then the MyMemory backup."""
    source_code = "auto" if src == AUTO else LANGS[src]
    target_code = LANGS[tgt]
    google_error = None

    try:
        translated = GoogleTranslator(source=source_code, target=target_code).translate(text)
        return translated, "Google Translate"
    except Exception as e:
        google_error = e

    try:
        return google_alternate(text, source_code, target_code), "Google Translate (alternate server)"
    except Exception:
        pass

    if src == AUTO:                          # the backup cannot auto-detect the language
        raise google_error
    try:
        backup = MyMemoryTranslator(source=src.lower(), target=tgt.lower())
        return " ".join(backup.translate(c) for c in split_text(text)), "MyMemory (backup)"
    except Exception:
        raise google_error


LANGS = get_languages()
NAMES = list(LANGS.keys())

# default selections
st.session_state.setdefault("src", AUTO)
st.session_state.setdefault("tgt", "Hindi")
st.session_state.setdefault("result", "")
st.session_state.setdefault("result_code", "")
st.session_state.setdefault("engine", "")


def swap_languages():
    if st.session_state.src != AUTO:
        st.session_state.src, st.session_state.tgt = st.session_state.tgt, st.session_state.src


st.title("🌐 Language Translator")
st.caption("Type or paste text, choose the languages and click Translate.")

col1, col2, col3 = st.columns([5, 1.5, 5])
with col1:
    st.selectbox("From", [AUTO] + NAMES, key="src")
with col2:
    st.write("")
    st.write("")
    st.button("⇄", on_click=swap_languages, help="Swap languages")
with col3:
    st.selectbox("To", NAMES, key="tgt")

text = st.text_area("Enter text", height=150, max_chars=MAX_CHARS, key="text",
                    placeholder="Type something to translate...")

if st.button("Translate", type="primary"):
    src, tgt = st.session_state.src, st.session_state.tgt
    if not text.strip():
        st.warning("Please enter some text first.")
    elif src == tgt:
        st.warning("Source and target languages are the same. Please choose different ones.")
    else:
        try:
            with st.spinner("Translating..."):
                result_text, engine = translate_text(text, src, tgt)
                st.session_state.result = result_text
                st.session_state.result_code = LANGS[tgt]
                st.session_state.engine = engine
        except Exception as e:
            st.session_state.result = ""
            st.error(f"Translation failed ({type(e).__name__}). Please check your internet "
                     "connection, or try another network, and try again.")

result = st.session_state.result
if result:
    st.subheader("Translation")
    st.success(result)
    st.caption(f"Translated using {st.session_state.engine}")
    if "MyMemory" in st.session_state.engine:
        st.warning("This result came from a backup service and may be inaccurate. "
                   "Try again later for a Google translation.")

    with st.expander("📋 Copy translation"):
        st.code(result, language=None)   # use the copy icon at the top right of this box

    if st.button("🔊 Listen"):
        code = st.session_state.result_code
        if code not in get_tts_languages():
            st.warning("Text-to-speech is not available for this language.")
        else:
            try:
                audio = io.BytesIO()
                gTTS(text=result, lang=code).write_to_fp(audio)
                st.audio(audio.getvalue(), format="audio/mp3")
            except Exception:
                st.error("Could not generate audio. Please check your internet connection.")