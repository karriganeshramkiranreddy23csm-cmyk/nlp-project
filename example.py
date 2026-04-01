import json
import sys
from pipeline import TextPreprocessor

if sys.platform == "win32":
    sys.stdout.reconfigure(encoding='utf-8')

def divider(title: str) -> None:
    print(f"\n{'=' * 70}")
    print(f"  {title}")
    print(f"{'=' * 70}")

def show_result(result: dict) -> None:
    print(f"\n  Original : {result['original']!r}")
    print(f"  Sentences: {result['sentences']}")
    print(f"  Tokens   : {result['tokens']}")
    print()

divider("1 - Basic Example")
tp = TextPreprocessor()
text = "Hello World! This is an NLP project. It's amazing, isn't it?"
result = tp.process(text)
show_result(result)
print("  JSON output:")
print(tp.to_json(result))

divider("2 - Custom Configuration (no stopwords, no lemmatization)")
tp_custom = TextPreprocessor(
    remove_stopwords=False,
    lemmatize=False,
)
text2 = "The runners were running quickly through the beautiful gardens."
result2 = tp_custom.process(text2)
show_result(result2)

divider("3 - Edge Cases (whitespace, numbers)")
tp_strict = TextPreprocessor(remove_numbers=True)
text3 = "   Wow!!!   There are 12345 reasons    to love NLP...   really???   "
result3 = tp_strict.process(text3)
show_result(result3)

divider("4 - Emoji Handling")
tp_emoji_remove = TextPreprocessor(handle_emojis="remove")
text4 = "I love NLP 😊🔥 It's the best! 🚀"
result4a = tp_emoji_remove.process(text4)
show_result(result4a)

tp_emoji_text = TextPreprocessor(handle_emojis="demojize")
result4b = tp_emoji_text.process(text4)
show_result(result4b)

divider("5 - Abbreviations & Contractions")
tp_abbr = TextPreprocessor()
text5 = "Dr. Smith doesn't believe it. He can't understand why they won't go."
result5 = tp_abbr.process(text5)
show_result(result5)

divider("6 - Batch Processing")
tp_batch = TextPreprocessor()
texts = [
    "Machine learning is a subset of AI.",
    "Natural language processing deals with text data.",
    "Deep learning models require large datasets.",
]
batch_results = tp_batch.process_batch(texts)
for i, res in enumerate(batch_results, 1):
    print(f"  -- Text {i} --")
    show_result(res)

divider("7 - Multi-paragraph Text")
tp_long = TextPreprocessor()
long_text = """
Artificial intelligence (AI) is transforming the world.
From healthcare to finance, AI applications are everywhere.

Natural Language Processing, or NLP, is a branch of AI.
It focuses on the interaction between computers and humans
through natural language.  The ultimate goal of NLP is to
read, decipher, understand, and make sense of human language
in a manner that is valuable.
"""
result7 = tp_long.process(long_text)
print(f"  Original length : {len(long_text)} chars")
print(f"  Sentences found : {len(result7['sentences'])}")
print(f"  Token groups    : {len(result7['tokens'])}")
print()
for i, (s, t) in enumerate(zip(result7["sentences"], result7["tokens"]), 1):
    print(f"  Sentence {i}: {s}")
    print(f"    Tokens : {t}")
    print()

print("\nAll examples completed successfully!\n")
