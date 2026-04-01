import re
import json
import logging
from typing import Dict, List, Optional, Any

import spacy
from spacy.tokens import Doc

try:
    import emoji
    _EMOJI_AVAILABLE = True
except ImportError:
    _EMOJI_AVAILABLE = False

logger = logging.getLogger(__name__)
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s │ %(name)s │ %(levelname)s │ %(message)s",
)

DEFAULT_CONFIG: Dict[str, Any] = {
    "lowercase": True,
    "remove_punctuation": True,
    "remove_stopwords": True,
    "remove_numbers": False,
    "lemmatize": True,
    "handle_emojis": "remove",
    "custom_stopwords": None,
    "min_token_length": 1,
    "expand_contractions": True,
    "spacy_model": "en_core_web_sm",
}

class TextPreprocessor:
    def __init__(self, **kwargs):
        self.config = {**DEFAULT_CONFIG, **{
            k: v for k, v in kwargs.items() if k in DEFAULT_CONFIG
        }}

        model_name = self.config["spacy_model"]
        try:
            self.nlp = spacy.load(model_name)
        except OSError:
            spacy.cli.download(model_name)
            self.nlp = spacy.load(model_name)

        self._stopwords = self.nlp.Defaults.stop_words.copy()
        if self.config["custom_stopwords"]:
            self._stopwords.update(set(self.config["custom_stopwords"]))

    def process(self, text: str) -> Dict[str, Any]:
        if not isinstance(text, str) or not text.strip():
            return {"original": text, "sentences": [], "tokens": []}

        cleaned = self._initial_clean(text)
        doc: Doc = self.nlp(cleaned)

        sentences: List[str] = []
        tokens: List[List[str]] = []

        for sent in doc.sents:
            filtered_tokens = self._filter_tokens(sent)
            sentence_str = " ".join(filtered_tokens)
            if sentence_str:
                sentences.append(sentence_str)
                tokens.append(filtered_tokens)

        return {
            "original": text,
            "sentences": sentences,
            "tokens": tokens,
        }

    def process_batch(self, texts: List[str]) -> List[Dict[str, Any]]:
        results: List[Dict[str, Any]] = []
        cleaned_texts = [self._initial_clean(t) for t in texts]

        for original, doc in zip(texts, self.nlp.pipe(cleaned_texts)):
            sentences: List[str] = []
            tokens: List[List[str]] = []

            for sent in doc.sents:
                filtered = self._filter_tokens(sent)
                sentence_str = " ".join(filtered)
                if sentence_str:
                    sentences.append(sentence_str)
                    tokens.append(filtered)

            results.append({
                "original": original,
                "sentences": sentences,
                "tokens": tokens,
            })
        return results

    def to_json(self, result: Dict[str, Any], indent: int = 2) -> str:
        return json.dumps(result, indent=indent, ensure_ascii=False)

    def _initial_clean(self, text: str) -> str:
        text = self._handle_emojis(text)
        if self.config["lowercase"]:
            text = text.lower()
        text = re.sub(r"\s+", " ", text).strip()
        return text

    def _filter_tokens(self, span) -> List[str]:
        kept: List[str] = []
        for token in span:
            if self.config["remove_punctuation"] and token.is_punct:
                continue
            if token.is_space:
                continue
            if self.config["remove_numbers"] and token.like_num:
                continue

            word = token.lemma_ if self.config["lemmatize"] else token.text
            if self.config["lowercase"]:
                word = word.lower()

            if self.config["remove_stopwords"] and word in self._stopwords:
                continue
            if self.config["remove_numbers"] and not word.isalpha():
                continue
            if len(word) < self.config["min_token_length"]:
                continue

            kept.append(word)
        return kept

    def _handle_emojis(self, text: str) -> str:
        mode = self.config["handle_emojis"]
        if mode == "keep" or not _EMOJI_AVAILABLE:
            return text

        if mode == "demojize":
            return emoji.demojize(text, delimiters=(" ", " "))

        return emoji.replace_emoji(text, replace="")

    def __repr__(self) -> str:
        cfg = ", ".join(f"{k}={v!r}" for k, v in self.config.items())
        return f"TextPreprocessor({cfg})"
