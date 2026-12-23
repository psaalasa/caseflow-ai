# Caseflow AI

**A customer support investigation system built with Python, RAG and LLMs.**

Caseflow AI is a project based around a fictional payments company, NexaPay. It investigates customer support tickets involving payments, refunds, subscriptions and account security.

When an analyst selects a ticket, the system retrieves the relevant customer and transaction records, searches the company's policy documents and runs the applicable policy checks. An LLM then uses the investigation context to produce a structured report containing supporting evidence, policy references and recommended next steps.

One of the main design decisions was to keep policy evaluation separate from LLM-generated content. Deterministic evaluators establish the policy outcome, while the LLM helps explain the investigation. The generated response is validated and checked against the evaluation results before it is returned.

## How it works

An investigation follows this process:

1. An analyst selects a customer support ticket.
2. The investigation engine retrieves the relevant customer, transaction and historical case records.
3. Deterministic evaluators assess the applicable duplicate-charge or subscription-billing policies.
4. The system searches the internal policy documents using semantic retrieval.
5. For applicable subscription investigations, exact policy sections can also be retrieved using their section identifiers.
6. The retrieved information and investigation records are passed to the LLM, which generates a structured report.
7. The response is checked for valid structure, supporting evidence and policy references.
8. The deterministic evaluation is reapplied as authoritative to prevent the generated response from contradicting the policy result.

The final report includes the investigation summary, relevant evidence, policy checks and recommended next steps. Where a financial decision requires authorisation, the system identifies the required approval rather than treating a recommendation as an approved action.

## Tech stack

- **Python** – Application and investigation logic
- **FastAPI** – Backend API
- **Streamlit** – Investigation dashboard
- **Groq** – LLM inference
- **Sentence Transformers** – Text embeddings
- **ChromaDB** – Persistent vector storage and policy retrieval
- **Pydantic** – Data validation and structured response models
- **Pytest** – Automated testing
- **Docker Compose** – Containerisation and deployment

## Implementation

The project uses six internal policy documents and synthetic customer, transaction, historical case and support ticket datasets.

The main components include:

- **Policy retrieval:** Markdown policies are parsed into sections, split into smaller chunks, embedded and stored in ChromaDB. The retrieval pipeline supports semantic search, duplicate-section filtering and exact section lookup.
- **Policy evaluation:** Separate deterministic evaluators handle duplicate-charge and subscription-billing investigations. They assess the relevant conditions and produce structured results.
- **LLM integration:** Groq is used to generate investigation reports from the retrieved records, policy information and evaluation results.
- **Response validation:** Generated responses are checked for the expected structure, evidence references and policy citations. The deterministic evaluation remains authoritative.
- **Backend API:** FastAPI exposes health-check and investigation endpoints.
- **Dashboard:** Streamlit provides an interface for selecting tickets and reviewing investigation reports, evidence, policy checks and recommendations.
- **Testing and retrieval evaluation:** Pytest covers the main application components, while a separate evaluation framework measures policy retrieval quality.
- **Containerisation:** Docker Compose runs the API and dashboard as separate services.

## System architecture

![Caseflow AI System Architecture](docs/architecture.png)

The application is split into a dashboard, API and investigation engine. The engine coordinates data retrieval, policy evaluation, semantic search and LLM generation. ChromaDB stores the policy embeddings, while Groq provides the external LLM inference.

The deterministic evaluators run independently of the LLM. This means the system does not rely on generated text to decide whether a policy condition has been met.

## Application screenshots

### Dashboard

The Streamlit dashboard is the main interface for working with support tickets. Analysts can select an investigation and review its summary, evidence, policy references, evaluation results and recommendation.

![Caseflow AI Dashboard](screenshots/dashboard.png)

### Successful investigation — TKT-3002

This case involves an annual subscription renewal where the required renewal notice was not recorded. The investigation identifies the applicable refund condition and the approval authority required before any refund can be issued.

![Successful investigation - 1](screenshots/successful-investigation.png)

![Successful investigation - 2](screenshots/successful-investigation-2.png)

![Successful investigation - 3](screenshots/successful-investigation-3.png)

![Successful investigation - 4](screenshots/successful-investigation-4.png)

### Ineligible refund investigation — TKT-3005

This case shows how the system handles a refund request that does not meet the applicable policy conditions. The failed eligibility check is reflected in the investigation result and recommendation.

![Ineligible investigation - 1](screenshots/ineligible-investigation.png)

![Ineligible investigation - 2](screenshots/ineligible-investigation-2.png)

![Ineligible investigation - 3](screenshots/ineligible-investigation-3.png)

![Ineligible investigation - 4](screenshots/ineligible-investigation-4.png)

### API documentation

The FastAPI backend exposes a health-check endpoint and an investigation endpoint. The interactive documentation allows developers to inspect the available operations and test investigations using ticket IDs.

![API overview](screenshots/API-overview.png)

![Investigation endpoint](screenshots/API-investigation-endpoint.png)

### API investigation response

The investigation endpoint returns structured JSON containing the ticket details, recommendation, supporting evidence, policy evaluation and required approval authority.

The following example shows the actual response for TKT-3002, including the individual policy checks.

![Investigation API response](screenshots/API-investigation-response.png)

![Investigation API policy evaluation](screenshots/API-investigation-response-2.png)

## Testing and evaluation

Automated tests cover the API, investigation engine, data loading, policy evaluators, retrieval components, LLM client and response schemas.

Run the test suite from the project root:

```bash
python -m pytest -q
```

The retrieval evaluation framework uses eight synthetic support tickets with manually annotated relevant policy references. Retrieval performance is measured using:

- **Recall@K** – Measures how many relevant policy references appear in the top K retrieved results.
- **Mean Reciprocal Rank (MRR)** – Measures how highly the first relevant result appears.

This provides a way to assess retrieval quality separately from the final LLM-generated investigation.

## Policy evaluation and human review

The system deliberately separates policy outcomes from LLM-generated recommendations.

For the supported investigation types, deterministic evaluators establish whether the relevant conditions are satisfied. The LLM uses those results to produce an explanation, but does not have authority to change the evaluation.

The system can identify when a case is eligible for human approval, but this does not mean a refund has been authorised or issued. Final financial decisions and actions remain subject to the appropriate human review.

## Running with Docker

### Prerequisites

- Docker Desktop
- A Groq API key

Clone the repository:

```bash
git clone https://github.com/psaalasa/caseflow-ai.git
cd caseflow-ai
```

Create an environment file:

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

The application is available at:

- **Dashboard:** http://localhost:8501
- **API documentation:** http://localhost:8000/docs
- **API health check:** http://localhost:8000/health

To stop the application:

```bash
docker compose down
```

## Running locally without Docker

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

Install the dependencies:

```bash
pip install -r requirements.txt
```

Configure your `.env` file with your Groq API key.

Initialise the policy vector store:

```bash
python -m src.vector_store
```

Start the API:

```bash
uvicorn app:app --reload
```

In a separate terminal, activate the virtual environment and start the dashboard:

```bash
streamlit run dashboard.py
```

## Disclaimer

NexaPay is a fictional company created for this project. All customer records, transactions, policies and support cases are synthetic. Caseflow AI is a portfolio project and is not intended for use in a live financial services environment.