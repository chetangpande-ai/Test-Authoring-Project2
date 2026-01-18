🎯 POC Goal (Very Clear)

Input: API functional requirement for ONE API
Output:

High-level functional test cases (Markdown)

Standalone Java RestAssured TestNG scripts

Using:

Open-source LLM

Open-source embeddings

Vector DB

Python + LangChain (single agent)

CPU-only



🧠 High-Level Architecture (POC Scope)
API Requirement (Text)
        |
        v
Single Agent (LangChain)
        |
        |---> RAG Retriever (Vector DB)
        |        - Existing test cases
        |        - Existing RestAssured scripts
        |        - QA/API standards
        |
        v
LLM Reasoning
   ├─ Generate Test Cases (Markdown)
   └─ Generate Java RestAssured TestNG Script
        |
        v
Print Output (Console)



🧩 Key Design Decisions (Why This Works)
✅ Single Agent

Enough for POC

Easier to debug

Still demonstrates “agentic reasoning”

✅ RAG (Lightweight)

Prevents hallucinated test structures

Forces reuse of real RestAssured patterns

✅ CPU-Friendly Models

No GPU dependency

Deterministic output