# verdict.md

## Pass: Yes

## Score: 9/10

## Justification

All 9 acceptance tests in `test_eval.py` pass successfully, confirming the wordfreq CLI tool correctly handles:

- **Basic frequency counting**: Words are counted case-insensitively with correct totals
- **Case insensitivity**: "HELLO hello Hello hElLo" all normalize to "hello: 4"
- **Punctuation stripping**: Punctuation attached to words is removed before counting ("hello," → "hello")
- **Tie handling**: Deterministic output ordering across repeated runs for same input
- **File argument**: Reading from file arguments works correctly
- **Stdin with no arguments**: Reads from stdin when no args provided
- **Top-10 limit**: Output is limited to at most 10 lines even with more unique words
- **Empty input**: Program handles gracefully without crashing
- **Single word**: Correctly counts and outputs a single repeated word

The implementation meets all core rubric criteria under **Correctness** and **CLI UX** categories from `evals.md`. The tie-handling test specifically validates the **Tie handling** rubric criterion requiring "consistent ordering across runs for same input."

**Minor limitations** (not tested but theoretically sound):
- Unicode/non-ASCII character handling would likely work given the `.lower()` and regex-based stripping
- Numbers-as-words handling would be consistent since digits are preserved in the regex
- No explicit help/usage flag, but the program gracefully handles missing/invalid args by falling back to stdin or treating input as text

The tool is production-ready for its stated purpose of printing the top-10 most frequent words from text, case-insensitive, with punctuation stripped.