#!/usr/bin/env python3
"""
AI Text Summarizer
------------------
An extractive text summarizer built from scratch in pure Python.
It scores every sentence by the frequency of its important words
(stop words removed) and picks the highest-scoring sentences,
keeping them in their original order.

Usage:
    python ai_text_summarizer.py                # paste text interactively
    python ai_text_summarizer.py article.txt    # summarize a text file
    python ai_text_summarizer.py --demo         # run with built-in sample text
    python ai_text_summarizer.py article.txt --sentences 5
"""

import argparse
import re
import sys
from collections import Counter

STOP_WORDS = {
    "a", "an", "the", "and", "or", "but", "if", "while", "with", "of", "at",
    "by", "for", "in", "into", "on", "to", "from", "up", "down", "out",
    "over", "under", "again", "further", "then", "once", "here", "there",
    "when", "where", "why", "how", "all", "any", "both", "each", "few",
    "more", "most", "other", "some", "such", "no", "nor", "not", "only",
    "own", "same", "so", "than", "too", "very", "can", "will", "just",
    "should", "now", "is", "am", "are", "was", "were", "be", "been", "being",
    "have", "has", "had", "having", "do", "does", "did", "doing", "would",
    "shall", "could", "may", "might", "must", "i", "you", "he", "she", "it",
    "we", "they", "them", "his", "her", "its", "our", "their", "this",
    "that", "these", "those", "as", "also", "because", "about", "between",
}

SAMPLE_TEXT = (
    "Artificial intelligence is transforming the way people work and learn. "
    "Modern AI systems can understand language, recognize images, and generate "
    "new content in seconds. Students use AI tools to summarize long articles, "
    "practice coding, and prepare for exams more efficiently. Businesses use "
    "AI to automate customer support, analyze data, and make faster decisions. "
    "At the same time, AI raises important questions about jobs, privacy, and "
    "accuracy. Experts say the best approach is to treat AI as a helpful "
    "assistant rather than a replacement for human thinking. Learning how AI "
    "works helps students use these tools responsibly and creatively. In the "
    "future, AI will likely become a normal part of classrooms, offices, and "
    "homes around the world."
)


def split_sentences(text: str) -> list[str]:
    """Split text into sentences using punctuation boundaries."""
    parts = re.split(r"(?<=[.!?])\s+", text.strip())
    return [p.strip() for p in parts if p.strip()]


def word_frequencies(text: str) -> Counter:
    """Count meaningful (non-stop) words, normalized by the max count."""
    words = re.findall(r"[a-zA-Z']+", text.lower())
    freq = Counter(w for w in words if w not in STOP_WORDS and len(w) > 2)
    if not freq:
        return freq
    max_freq = max(freq.values())
    return Counter({w: c / max_freq for w, c in freq.items()})


def score_sentence(sentence: str, freq: Counter) -> float:
    words = re.findall(r"[a-zA-Z']+", sentence.lower())
    if not words:
        return 0.0
    return sum(freq.get(w, 0.0) for w in words) / len(words)


def summarize(text: str, num_sentences: int = 3) -> str:
    sentences = split_sentences(text)
    if len(sentences) <= num_sentences:
        return text.strip()
    freq = word_frequencies(text)
    scored = [(score_sentence(s, freq), i, s) for i, s in enumerate(sentences)]
    top = sorted(scored, reverse=True)[:num_sentences]
    top_in_order = sorted(top, key=lambda x: x[1])
    return " ".join(s for _, _, s in top_in_order)


def main() -> None:
    parser = argparse.ArgumentParser(description="AI Text Summarizer")
    parser.add_argument("file", nargs="?", help="Path to a .txt file to summarize")
    parser.add_argument("--sentences", type=int, default=3,
                        help="Number of sentences in the summary (default: 3)")
    parser.add_argument("--demo", action="store_true",
                        help="Run with built-in sample text")
    args = parser.parse_args()

    if args.demo:
        text = SAMPLE_TEXT
    elif args.file:
        try:
            with open(args.file, "r", encoding="utf-8") as fh:
                text = fh.read()
        except OSError as exc:
            print(f"Error: could not read file: {exc}")
            sys.exit(1)
    else:
        print("Paste your text below, then press Enter twice to finish:")
        lines = []
        try:
            while True:
                line = input()
                if not line.strip() and lines:
                    break
                lines.append(line)
        except EOFError:
            pass
        text = " ".join(lines)

    if not text.strip():
        print("No text provided. Nothing to summarize.")
        return

    summary = summarize(text, args.sentences)
    print("\n--- SUMMARY ---")
    print(summary)
    original_words = len(text.split())
    summary_words = len(summary.split())
    if original_words:
        reduction = 100 - (summary_words * 100 // original_words)
        print(f"\n({original_words} words -> {summary_words} words, {reduction}% shorter)")


if __name__ == "__main__":
    main()
