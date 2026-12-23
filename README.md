# Caseflow AI

**An AI-powered customer support investigation system built with Python, RAG and LLMs.**

Caseflow AI explores how AI can support real business processes beyond conventional chatbot interactions.

Built around a fictional payments company, NexaPay, the system helps customer support analysts investigate issues involving payments, refunds, subscriptions and account security.

When a support ticket is submitted, Caseflow AI retrieves relevant customer and transaction information, evaluates applicable company policies, and uses that evidence to generate a structured investigation report with supporting references and recommended next steps.

A key design principle is that the LLM does not independently determine policy outcomes. Deterministic evaluators establish the applicable policy result, while the LLM generates supporting investigation content. The final response is validated to ensure it remains consistent with the deterministic evaluation.

## How it works

The investigation workflow is:

1. A customer support analyst selects a support ticket.
2. The investigation engine retrieves the relevant customer, transaction and historical case information.
3. Deterministic policy evaluators assess applicable conditions for duplicate-charge and subscription-billing investigations.
4. Relevant sections are retrieved from internal policy documents using Retrieval-Augmented Generation (RAG).
5. For applicable subscription investigations, the system can also retrieve exact policy sections using their identifiers.
6. An LLM analyses the available investigation context and generates a structured report.
7. The generated response is validated against the expected structure, evidence references and policy citations.
8. The deterministic evaluation is reapplied as authoritative to prevent the generated response from contradicting the policy outcome.

The resulting report presents the investigation outcome, supporting evidence, relevant policy references and recommended next steps. Human review remains part of the process, particularly for sensitive financial and security-related decisions.

## Tech stack

- **Python** – Core application and investigation logic
- **FastAPI** – Backend API
- **Streamlit** – Interactive investigation dashboard
- **Groq** – LLM inference
- **Sentence Transformers** – Generating text embeddings
- **ChromaDB** – Persistent policy document storage and retrieval
- **Pydantic** – Data validation and structured outputs
- **Pytest** – Automated testing
- **Docker Compose** – Containerisation and application deployment

## Current progress

The core investigation system has been implemented, including the retrieval pipeline, deterministic policy evaluators, LLM integration, backend API and interactive dashboard.

The project uses a fictional company knowledge base and structured synthetic customer, transaction and support datasets to demonstrate how policy-driven investigations can be supported by AI.

**Completed:**
- Created six internal policy documents covering refunds, subscriptions, payment disputes, customer support, escalation and account security.
- Built a document parsing and chunking pipeline.
- Generated embeddings and stored policy chunks in ChromaDB.
- Implemented semantic policy search, duplicate-section filtering and exact policy-section lookup.
- Created synthetic customer, transaction, historical case, merchant order and support ticket datasets.
- Implemented deterministic evaluators for duplicate-charge and subscription-billing investigations.
- Integrated Groq for LLM-generated investigation reports.
- Added response structure, evidence and policy-reference validation.
- Built a FastAPI backend with health checks and investigation endpoints.
- Developed a Streamlit dashboard for reviewing investigation results.
- Created a retrieval evaluation framework using a golden dataset.
- Added automated tests covering the core application components.
- Containerised the API and dashboard using Docker Compose.

## System architecture

![Caseflow AI System Architecture](docs/architecture.png)

The system separates the dashboard, API, investigation engine, policy retrieval infrastructure and external LLM integration. Deterministic evaluation provides an authoritative policy outcome, while the LLM supports the generation of structured investigation reports.

## Application screenshots

### Application dashboard

The Streamlit dashboard provides the interface for selecting support tickets, reviewing investigation results, examining supporting evidence and policy references, and assessing recommendations.

![Caseflow AI Dashboard](screenshots/dashboard.png)

### Successful investigation — TKT-3002

This example demonstrates an investigation where the applicable policy conditions are satisfied, with supporting evidence, policy references and a recommendation requiring human review.

![Successful investigation - 1](screenshots/successful-investigation.png)

![Successful investigation - 2](screenshots/successful-investigation-2.png)

![Successful investigation - 3](screenshots/successful-investigation-3.png)

![Successful investigation - 4](screenshots/successful-investigation-4.png)

### Ineligible refund investigation — TKT-3005

This example demonstrates how Caseflow AI identifies an unmet refund eligibility condition and produces a recommendation consistent with the applicable policy.

![Ineligible investigation - 1](screenshots/ineligible-investigation.png)

![Ineligible investigation - 2](screenshots/ineligible-investigation-2.png)

![Ineligible investigation - 3](screenshots/ineligible-investigation-3.png)

![Ineligible investigation - 4](screenshots/ineligible-investigation-4.png)

### API documentation

Caseflow AI exposes its investigation engine through a FastAPI backend. The API provides a health-check endpoint and a ticket investigation endpoint that returns structured recommendations, supporting evidence, policy evaluations and human-approval requirements.

![API overview](screenshots/API-overview.png)

![Investigation endpoint](screenshots/API-investigation-endpoint.png)

### API investigation response

The API returns structured investigation results, including policy decisions, approval requirements and individual deterministic evaluation checks.

![Investigation API response](screenshots/API-investigation-response.png)

![Investigation API policy evaluation](screenshots/API-investigation-response-2.png)

## Testing and evaluation

The project includes automated tests covering the API, investigation engine, data loading, policy evaluators, retrieval components, LLM client and response schemas.

Run the test suite:

```bash
python -m pytest -q
```

The retrieval evaluation framework uses eight synthetic support tickets with manually annotated relevant policy references. Retrieval quality is assessed using Recall@K and Mean Reciprocal Rank (MRR).

## Responsible AI

An important design consideration is ensuring the system doesn't present assumptions as facts or make decisions it isn't authorised to make.

Deterministic evaluators establish policy outcomes for supported investigation types. The LLM generates supporting investigation content but cannot override those outcomes.

Recommendations should be grounded in available records and retrieved policies. Financial actions and security-related decisions remain subject to appropriate human review and approval.

## Running with Docker

### Prerequisites

- Docker Desktop
- A Groq API key

Clone the repository:

```bash
git clone https://github.com/psaalasa/caseflow-ai.git
cd caseflow-ai
```

Create your environment file:

```powershell
Copy-Item .env.example .env
```

Add your Groq API key to `.env`:

```text
GROQ_API_KEY=your_groq_api_key_here
```

Build the application:

```bash
docker compose build
```

Initialise the policy vector store:

```bash
docker compose run --rm api python -m src.vector_store
```

Start the application:

```bash
docker compose up -d
```

Access the application:

- **Dashboard:** http://localhost:8501
- **API documentation:** http://localhost:8000/docs
- **API health check:** http://localhost:8000/health

Stop the application:

```bash
docker compose down
```

## Running locally without Docker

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

Configure your `.env` file with your Groq API key, then initialise the policy vector store:

```bash
python -m src.vector_store
```

Start the API:

```bash
uvicorn app:app --reload
```

In a separate terminal, start the dashboard:

```bash
streamlit run dashboard.py
```

## Disclaimer

NexaPay is a fictional company created for this project. All customer records, transactions, policies and support cases are synthetic. Caseflow AI is a portfolio project and is not intended for use in a live financial services environment.