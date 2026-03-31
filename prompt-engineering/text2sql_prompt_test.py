"""
Lesson 2.3 — Text2SQL Prompt Testing
Tests zero-shot and few-shot prompting strategies using Google Gemini.
"""

import json
import os
from pathlib import Path
from dotenv import load_dotenv
from google import genai

# Load .env from trainllms root
load_dotenv(Path(__file__).parent.parent / ".env")

# ── Config ───────────────────────────────────────────────────────────────────
MODEL      = "gemini-2.5-flash-lite"
TEST_FILE  = Path(__file__).parent.parent / "external-projects/inference-efficiency-benchmarks/question-answering/text2sql/data/test.jsonl"
TRAIN_FILE = Path(__file__).parent.parent / "external-projects/inference-efficiency-benchmarks/question-answering/text2sql/data/train.jsonl"
N_TEST     = 5
N_SHOTS    = 3

# ── Load data ─────────────────────────────────────────────────────────────────
def load_jsonl(path):
    with open(path) as f:
        return [json.loads(line) for line in f]

# ── System prompt ─────────────────────────────────────────────────────────────
SYSTEM_PROMPT = """You are a SQL expert.
Given a database schema and a natural language question, write a SQLite-compatible SQL query that answers the question.

Rules:
- Use UPPERCASE SQL keywords (SELECT, FROM, WHERE, etc.)
- Output ONLY the SQL query — no explanation, no markdown, no code blocks
- Use only tables and columns that exist in the provided schema"""

# ── Prompting strategies ──────────────────────────────────────────────────────
def zero_shot_prompt(question):
    return question

def few_shot_prompt(question, examples):
    shots = ""
    for ex in examples:
        shots += f"Input: {ex['question']}\nOutput: {ex['answer']}\n\n"
    return f"{shots}Input: {question}\nOutput:"

# ── Run a single call ─────────────────────────────────────────────────────────
def run(client, prompt):
    response = client.models.generate_content(
        model=MODEL,
        contents=f"{SYSTEM_PROMPT}\n\n{prompt}"
    )
    return response.text.strip().strip("`").strip()

# ── Simple evaluator ──────────────────────────────────────────────────────────
def quick_check(predicted, expected):
    pred = predicted.upper().strip().rstrip(";")
    exp  = expected.upper().strip().rstrip(";")
    if pred == exp:
        return "✓ exact"
    elif any(k in pred for k in exp.split() if len(k) > 3):
        return "≈ close"
    return "✗ wrong"

# ── Main ──────────────────────────────────────────────────────────────────────
def main():
    api_key = os.getenv("GOOGLE_GENAI_API_KEY")
    if not api_key:
        print("GOOGLE_GENAI_API_KEY not found")
        return

    client = genai.Client(api_key=api_key)

    test_data  = load_jsonl(TEST_FILE)[:N_TEST]
    train_data = load_jsonl(TRAIN_FILE)[:N_SHOTS]

    print(f"\nTesting {N_TEST} examples | Model: {MODEL}\n")
    print(f"{'#':<3} {'Strategy':<12} {'Match':<10} {'Expected SQL':<55} {'Predicted SQL'}")
    print("-" * 140)

    for i, example in enumerate(test_data):
        question = example["question"]
        expected = example["answer"]

        for strategy, prompt in [
            ("zero-shot", zero_shot_prompt(question)),
            ("few-shot",  few_shot_prompt(question, train_data)),
        ]:
            predicted = run(client, prompt)
            match = quick_check(predicted, expected)
            print(f"{i+1:<3} {strategy:<12} {match:<10} {expected:<55} {predicted}")
        print()

if __name__ == "__main__":
    main()
