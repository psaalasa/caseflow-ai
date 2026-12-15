# Caseflow AI

**An AI-powered customer support investigation system built with Python, RAG and LLMs.**

Caseflow AI is a project I'm building to explore how AI can be used to support real business processes, rather than simply answering questions through a chatbot.

The idea is to create a system that helps customer support teams investigate issues involving payments, refunds, subscriptions and account security.

When a customer raises an issue, Caseflow AI aims to retrieve the relevant company policies, look up customer and transaction information, and use that evidence to produce a structured investigation report with recommended next steps.

The goal is to make the investigation process more efficient while keeping decisions grounded in company policy and available evidence.

## How it works

The planned workflow is:

1. A customer support ticket is submitted.
2. The system analyses the complaint and identifies the type of issue.
3. Relevant sections are retrieved from the company's internal policy documents using Retrieval-Augmented Generation (RAG).
4. The system uses controlled tools to retrieve customer information, transaction history and previous cases.
5. An LLM analyses the available information and generates an investigation report.
6. The report includes supporting evidence, relevant policy references, missing information and a recommended course of action.

Cases involving potential fraud, account security concerns or insufficient evidence should be escalated for human review rather than handled automatically.

## Tech stack

- **Python** – Core application logic
- **FastAPI** – Backend API
- **Groq** – LLM inference
- **Sentence Transformers** – Generating text embeddings
- **ChromaDB** – Storing and retrieving policy document embeddings
- **Pydantic** – Data validation and structured outputs
- **Pytest** – Automated testing
- **Docker** – Planned containerisation and deployment

## Current progress

The initial retrieval pipeline is implemented and tested. I've created a fictional company knowledge base, structured synthetic customer and transaction datasets, and built a retrieval evaluation framework to assess how effectively the system finds relevant policy sections.

**Completed:**
- Created six internal policy documents covering refunds, subscriptions, payment disputes, customer support, escalation and account security.
- Built a document parsing and chunking pipeline.
- Generated embeddings and stored policy chunks in ChromaDB.
- Implemented semantic search with duplicate-section filtering.
- Created synthetic customer, transaction, historical case and support ticket datasets.
- Built an initial retrieval evaluation framework.
- Added automated tests for the core components.

**Currently working on:**
- Integrating an LLM into the investigation workflow.
- Building tools for customer and transaction lookups.
- Generating structured investigation reports.
- Developing the FastAPI backend.
- Containerising and deploying the application.

## Retrieval evaluation

I've started evaluating retrieval quality using eight synthetic support tickets with manually annotated relevant policy references.

| Metric | Initial result |
|---|---:|
| Recall@5 | 37.50% |
| Recall@10 | 50.00% |
| Mean Reciprocal Rank | 0.4604 |

These are early baseline results, not final performance figures. The evaluation is helping identify where retrieval needs improvement before it becomes part of the wider investigation workflow.

## Responsible AI

An important part of this project is making sure the system doesn't present assumptions as facts or make decisions it isn't authorised to make.

Recommendations should be supported by retrieved policies and available evidence. Financial actions and security-related decisions remain subject to human review and approval.

## Running locally

Clone the repository:

```bash
git clone YOUR_REPOSITORY_URL
cd caseflow-ai
```

Create and activate a virtual environment:

```bash
python -m venv .venv
```

On Windows:

```powershell
.venv\Scripts\Activate.ps1
```

Install the dependencies:

```bash
pip install -r requirements.txt
```

Run the tests:

```bash
python -m pytest tests/ -v
```

## Disclaimer

NexaPay is a fictional company created for this project. All customer records, transactions, policies and support cases are synthetic. Caseflow AI is being developed as a portfolio project and is not intended for use in a live financial services environment.