# ai-text-summarizer

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)

An extractive AI text summarizer built from scratch in pure Python. It scores every sentence by the frequency of its important words and picks the best ones to build a short, readable summary.

## Features

- Sentence scoring using normalized word frequencies with stop-word removal
- Keeps summary sentences in their original order for readability
- Summarize a text file, pasted text, or the built-in demo article
- Adjustable summary length with `--sentences`
- Shows word-count reduction percentage
- No external libraries required

## How to run

Requires Python 3.10 or newer.

```
git clone https://github.com/shabdvyas/ai-text-summarizer.git
cd ai-text-summarizer
python ai_text_summarizer.py --demo
python ai_text_summarizer.py article.txt --sentences 5
```

## Author

Shabd Vyas — AI Engineer

- Website: https://shabdvyas.in
- LinkedIn: https://www.linkedin.com/in/shabdvyas
