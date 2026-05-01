# Google Translate Scrambler

A small command-line tool that repeatedly translates text through random languages before translating it back to English. The result is usually a distorted, funny version of the original phrase.

This project uses the unofficial `googletrans` package, so it depends on Google Translate behaviour that can change over time.

## Features

- Scrambles text through a configurable number of translation steps.
- Supports printing each intermediate translation.
- Lets you choose the final output language.
- Can be run interactively or with text passed as command-line arguments.

## Setup

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

## Usage

Run with a prompt:

```bash
python main.py
```

Pass text directly:

```bash
python main.py "The quick brown fox jumps over the lazy dog"
```

Show each translation step:

```bash
python main.py "Hello world" --show-steps
```

Change the number of translations:

```bash
python main.py "Hello world" --translations 25
```

Translate the final result to another language:

```bash
python main.py "Hello world" --output-language fr
```

## Notes

Some language pairs can fail or produce unusual output depending on the upstream translation service. If requests fail repeatedly, try lowering `--translations` or increasing `--delay`.
