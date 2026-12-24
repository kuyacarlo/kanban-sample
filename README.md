# wordfreq CLI

A command-line tool that prints the top-10 most frequent words from text, case-insensitive with punctuation stripped.

## Usage

```bash
# From stdin
echo "Hello world! This is a test." | python3 wordfreq.py

# With a file argument
python3 wordfreq.py path/to/file.txt

# With - flag for stdin pipe
python3 wordfreq.py -
```

## Examples

### Basic usage with stdin

```bash
$ echo "Hello, world! Hello again, world." | python3 wordfreq.py
hello: 2
world: 2
```

### Case insensitivity

```bash
$ echo "HELLO hello Hello hElLo" | python3 wordfreq.py
hello: 4
```

### Reading from a file

```bash
$ python3 wordfreq.py words.txt
the: 42
and: 35
of: 28
```

### Top-10 limit

Even with more than 10 unique words, only the top 10 by frequency are shown.

## How it works

- Words are normalized to lowercase
- Punctuation is stripped from words (non-alphanumeric characters replaced with spaces)
- Output is limited to the top-10 most frequent words
- Ties are handled deterministically using Python's Counter.most_common()