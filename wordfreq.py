#!/usr/bin/env python3
"""wordfreq: Print the top-10 most frequent words from text, case-insensitive, punctuation stripped."""

import sys
import re
import json
from collections import Counter


def strip_punctuation(text: str) -> str:
    """Remove punctuation from text, replacing non-alphanumeric chars with spaces."""
    # Replace anything that's not a letter, digit, or whitespace with a space
    cleaned = re.sub(r'[^a-zA-Z09\\s]', ' ', text)
    return cleaned


def get_top_words(text: str, n: int = 10) -> list[tuple[str, int]]:
    """Return the top N most frequent words in text, case-insensitive, punctuation stripped."""
    cleaned = strip_punctuation(text).lower()
    words = cleaned.split()
    word_counts = Counter(words)
    return word_counts.most_common(n)


def main():
    json_mode = '--json' in sys.argv

    # Remove --json flag from argv if present so it doesn't interfere with arg parsing
    args = [arg for arg in sys.argv[1:] if arg != '--json']

    if len(args) < 1:
        # Read from stdin
        text = sys.stdin.read()
    elif len(args) == 1:
        # Single argument - could be stdin pipe or file arg
        arg = args[0]
        if arg == '-':
            text = sys.stdin.read()
        else:
            # Try as file
            try:
                with open(arg, 'r') as f:
                    text = f.read()
            except FileNotFoundError:
                # Treat as text input
                text = arg
    else:
        # Multiple args - first is file, rest are ignored or treat all as text
        with open(args[0], 'r') as f:
            text = f.read()

    top_words = get_top_words(text, n=10)

    if json_mode:
        if not top_words:
            # Empty input produces valid JSON {}
            print("{}")
        else:
            # Output as compact JSON key-value mapping
            word_dict = {word: count for word, count in top_words}
            print(json.dumps(word_dict, separators=(',', ':')))
    else:
        for word, count in top_words:
            print(f"{word}: {count}")


if __name__ == '__main__':
    main()