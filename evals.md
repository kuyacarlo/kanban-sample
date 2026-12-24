# wordfreq CLI Evals

## Rubric

### Correctness

| Criterion | Description | Pass Condition |
|---|---|---|
| Basic frequency counting | Tool correctly counts word frequencies case-insensitively, stripping punctuation. | Top-10 output matches expected counts for simple input. |
| Case insensitivity | "Hello" and "hello" are treated as the same word. | Mixed-case input produces lower-case output keys. |
| Punctuation stripping | Punctuation attached to words is removed before counting. | "hello," and "hello" both count as "hello". |
| Tie handling | When words have equal frequency, output is deterministic. | Consistent ordering across runs for same input. |

### Edge Cases

| Criterion | Description | Pass Condition |
|---|---|---|
| Empty input | No words in input produces no output (or empty top-10). | Program handles gracefully, no crash. |
| Single-word input | Only one unique word in input. | That word appears in top-10 with correct count. |
| All same word | Input consists of repeated same word. | Word appears with correct total count. |
| Numbers as words | Numeric characters within text are handled. | Digits attached to words are either kept or stripped consistently. |
| Special characters | Various punctuation marks (commas, periods, quotes, etc.). | All punctuation is consistently stripped. |
| Unicode / non-ASCII | Text containing non-English characters. | Program does not crash; handling is consistent. |

### CLI UX

| Criterion | Description | Pass Condition |
|---|---|---|
| No arguments | Reading from stdin when no args provided. | Program waits for stdin input and produces output. |
| File argument | Reading from a file passed as argument. | Program reads and processes the file correctly. |
| Multiple top words | Output is limited to top-10 even if more unique words exist. | Only 10 lines (or fewer) of output produced. |
| Help/usage | Program handles missing/invalid args gracefully. | No crash; usage info or sensible default behavior. |