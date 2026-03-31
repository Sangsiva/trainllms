# LLM Learning Curriculum

## How this works
- Open Claude Code in the `trainllms` directory and say something like "let's study" or "what's next"
- Claude will check your progress and guide you through the next lesson
- Each phase builds on the previous one — don't skip ahead

---

## Phase 1: Foundations (Week 1-2)
> Goal: Understand what LLMs are, how they work, and how data flows through them

- [x] **1.1** What is a language model? Tokens, embeddings, attention
- [x] **1.2** Transformer architecture — encoder, decoder, self-attention
- [x] **1.3** Pre-training vs fine-tuning vs prompting — when to use what
- [x] **1.4** Explore the `text2sql` dataset — understand train/test/job_description format
- [x] **1.5** Explore 2 more datasets from inference-efficiency-benchmarks — compare structures

## Phase 2: Prompt Engineering & Evaluation (Week 3-4)
> Goal: Learn to get the most out of existing models before training your own

- [x] **2.1** Zero-shot, few-shot, chain-of-thought prompting
- [x] **2.2** System prompts and structured output
- [x] **2.3** Build a simple Text2SQL prompt and test it against a model
- [x] **2.4** Evaluation basics — accuracy, LLM-as-a-judge, cost/latency tradeoffs
- [x] **2.5** Run an eval from the benchmarks repo (classification or text2sql)

## Phase 3: Fine-Tuning (Week 5-7)
> Goal: Train your first model and understand the fine-tuning workflow

- [ ] **3.1** Fine-tuning concepts — full fine-tune, LoRA, QLoRA, adapters
- [ ] **3.2** Hugging Face ecosystem — transformers, datasets, PEFT, TRL
- [ ] **3.3** Prepare a Text2SQL dataset in the right format
- [ ] **3.4** Fine-tune a small model (Qwen3-0.6B or Llama 3.2-1B) with LoRA on Colab
- [ ] **3.5** Evaluate your fine-tuned model vs a frontier model on the same test set

## Phase 4: Going Deeper (Week 8+)
> Goal: Explore advanced topics based on your interests

- [ ] **4.1** Distillation — training small models from large model outputs
- [ ] **4.2** RLHF / DPO — alignment techniques
- [ ] **4.3** Serving and inference optimization (vLLM, quantization)
- [ ] **4.4** RAG — retrieval-augmented generation
- [ ] **4.5** Build an end-to-end project: custom Text2SQL model for your own database

---

## Progress Log

| Date | Lesson | Notes |
|------|--------|-------|
| 2026-03-26 | 1.1 — Tokens, Embeddings, Attention | 2/2 quiz questions correct. Solid grasp of fundamentals. |
| 2026-03-26 | 1.2 — Transformer Architecture | 3/3 correct. Strong understanding of encoder vs decoder. Connected Q/K/V to autoregressive generation unprompted. |
| 2026-03-26 | 1.3 — Pre-training vs Fine-tuning vs Prompting | Gave a production-grade answer: few-shot → chain-of-thought with Python validation → fine-tuning with retraining strategy. Senior-level thinking. |
| 2026-03-26 | 1.4 — Exploring the Text2SQL Dataset | Correctly identified SQL dialect compatibility and structured output as key production constraints. Strong practical instincts. |
| 2026-03-26 | 1.5 — Comparing Dataset Structures | Correctly ranked training data needs. Strong reasoning on base model knowledge gaps vs domain-specific learning. |
| 2026-03-26 | 2.1 — Zero-shot, Few-shot, Chain-of-thought | Unprompted connected CoT to tool calling and ReAct pattern. Systems-level thinking. |
| 2026-03-26 | 2.2 — System Prompts & Structured Output | Designed a full production-grade Text2SQL system prompt: schema injection + dual expertise + 3-step validation + JSON output contract. |
| 2026-03-26 | 2.3 — Build & Test Text2SQL Prompt | Ran live tests on Gemini 2.5 Flash Lite. Zero-shot vs few-shot comparison. Found real failure on multi-column aggregation — chain-of-thought needed. |
| 2026-03-26 | 2.4 — Evaluation Basics | Correctly identified need for deterministic validation pipeline over LLM-as-a-judge for banking. Understanding of eval vs generation distinction. |
| 2026-03-26 | 2.5 — Run Benchmarks Eval | Ran live eval: 5 examples, 1.7s, $0.000114. Found markdown leakage and missing column bugs. Observed cost vs quality tradeoff in real data. |
