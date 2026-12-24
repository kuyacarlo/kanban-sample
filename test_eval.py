#!/usr/bin/env python3
"""Acceptance tests for wordfreq CLI.
Exits 0 iff all tests pass, exits non-zero otherwise.

Adds --json flag test cases that verify JSON output validity and word-count mapping.
"""

import json
import subprocess
import sys
import os

WORDFREQ = os.path.join(os.path.dirname(os.path.abspath(__file__)), "wordfreq.py")

def run_wordfreq(input_text, args=None):
    """Run wordfreq.py with the given input text via stdin."""
    cmd = [sys.executable, WORDFREQ]
    if args:
        cmd.extend(args)
    result = subprocess.run(
        cmd,
        input=input_text,
        capture_output=True,
        text=True,
        timeout=10,
    )
    return result

def test_basic_frequency_counting():
    """Test basic word frequency counting."""
    text = "Hello, world! This is a test. Hello again, world."
    result = run_wordfreq(text)
    assert result.returncode == 0, f"Expected exit 0, got {result.returncode}"
    output = result.stdout.strip()
    lines = output.split("\n")
    # Should have hello: 2, world: 2, and others
    assert any("hello: 2" in line for line in lines), f"Expected 'hello: 2' in output: {lines}"
    assert any("world: 2" in line for line in lines), f"Expected 'world: 2' in output: {lines}"

def test_case_insensitivity():
    """Test that case is ignored."""
    text = "HELLO hello Hello hElLo"
    result = run_wordfreq(text)
    assert result.returncode == 0
    output = result.stdout.strip()
    assert "hello: 4" in output, f"Expected 'hello: 4', got: {output}"

def test_punctuation_stripping():
    """Test that punctuation is stripped from words."""
    text = "Hello, world! Hello; world. Hello: world?"
    result = run_wordfreq(text)
    assert result.returncode == 0
    output = result.stdout.strip()
    assert "hello: 3" in output, f"Expected 'hello: 3', got: {output}"
    assert "world: 3" in output, f"Expected 'world: 3', got: {output}"

def test_file_argument():
    """Test reading from a file argument."""
    test_file = "/tmp/test_wordfreq.txt"
    with open(test_file, "w") as f:
        f.write("Test input for file argument test.\nOther words here.")
    result = run_wordfreq("", args=[test_file])
    assert result.returncode == 0, f"Expected exit 0, got {result.returncode}"
    output = result.stdout.strip()
    assert "test: 2" in output, f"Expected 'test: 2', got: {output}"

def test_no_arguments_stdin():
    """Test reading from stdin with no arguments."""
    text = "stdin test input for no args"
    result = run_wordfreq(text)
    assert result.returncode == 0, f"Expected exit 0, got {result.returncode}"
    output = result.stdout.strip()
    assert "stdin: 1" in output or "test: 1" in output, f"Expected word in output, got: {output}"

def test_top_10_limit():
    """Test that only top-10 words are output even with more unique words."""
    words = ["word{}".format(i) for i in range(15)]
    text = " ".join(words) * 10  # Each word appears 10 times
    result = run_wordfreq(text)
    assert result.returncode == 0
    output = result.stdout.strip()
    lines = output.split("\n")
    # Should have at most 10 lines (or fewer if some words have same count)
    assert len(lines) <= 10, f"Expected at most 10 lines, got {len(lines)}: {lines}"

def test_empty_input():
    """Test handling of empty input."""
    result = run_wordfreq("")
    assert result.returncode == 0, f"Expected exit 0 for empty input, got {result.returncode}"
    output = result.stdout.strip()
    # Should not crash, may have no output or empty lines

def test_single_word():
    """Test with a single repeated word."""
    text = "foo foo foo foo foo"
    result = run_wordfreq(text)
    assert result.returncode == 0
    output = result.stdout.strip()
    assert "foo: 5" in output, f"Expected 'foo: 5', got: {output}"

def test_tie_handling():
    """Test deterministic output when words have equal frequency."""
    text = "alpha beta alpha beta gamma gamma"
    result1 = run_wordfreq(text)
    result2 = run_wordfreq(text)
    # Both should produce same ordering
    output1 = result1.stdout.strip()
    output2 = result2.stdout.strip()
    # They should be identical since the input is identical
    assert output1 == output2, f"Tie handling not deterministic: {output1} vs {output2}"

def test_json_standard_input():
    """Test --json flag with standard input produces valid JSON."""
    text = "Hello, world! Hello again, world."
    result = run_wordfreq(text, args=["--json"])
    assert result.returncode == 0, f"Expected exit 0, got {result.returncode} {result.stderr}"
    output = result.stdout.strip()
    # Should be valid JSON
    parsed = json.loads(output)
    # Should have correct word-count mapping
    assert isinstance(parsed, dict), f"Expected dict from JSON, got {type(parsed)}"
    assert "hello" in parsed, f"Expected 'hello' key in JSON output: {output}"
    assert "world" in parsed, f"Expected 'world' key in JSON output: {output}"
    assert parsed["hello"] == 2, f"Expected hello count 2, got {parsed.get('hello')}"
    assert parsed["world"] == 2, f"Expected world count 2, got {parsed.get('world')}"

def test_json_empty_input():
    """Test --json flag with empty input produces valid empty JSON."""
    result = run_wordfreq("", args=["--json"])
    assert result.returncode == 0, f"Expected exit 0 for empty input, got {result.returncode} {result.stderr}"
    output = result.stdout.strip()
    # Should be valid JSON (empty dict)
    parsed = json.loads(output)
    assert isinstance(parsed, dict), f"Expected dict from JSON, got {type(parsed)}"
    assert len(parsed) == 0, f"Expected empty dict, got {parsed}"
