# Evaluated & Guardrailed AI Agent

Building an AI application that generates answers is one thing. Making sure those answers follow expectations, stay relevant to the input and don't violate basic policies is a different challenge.

I wanted to explore that second part with this project.

The idea was to build a small AI application with validation and evaluation built into its workflow, rather than simply accepting whatever response the LLM generates.

I used Pydantic to validate incoming requests and added checks at both the input and output stages. I also experimented with a lexical grounding check to get a basic indication of how closely a generated answer relates to the supplied context.

Another part of the project is the evaluation suite. I wanted a repeatable way to test the application whenever its logic changes, so I added deterministic evaluation cases, Pytest tests and a GitHub Actions workflow.

### What I worked on

- Added request validation using Pydantic.
- Implemented basic input policy checks.
- Added output validation before returning responses.
- Built a lexical-overlap check to measure the relationship between an answer and its context.
- Created deterministic evaluation cases.
- Added automated tests using Pytest.
- Integrated GitHub Actions to run tests as part of CI.

### Running it locally

I'm using Python 3.11 for this project.

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
```

Start the application:

```powershell
uvicorn app.main:app --reload
```

The API documentation is available at:

`http://127.0.0.1:8000/docs`

### Available endpoints

- `/ask` – Submit a request to the AI application.
- `/evaluate` – Run the evaluation workflow.
- `/health` – Check application health.

To run the automated tests:

```powershell
pytest -q
```

### What I would improve next

The current grounding check uses lexical overlap between the answer and its context. It's a simple, transparent signal, but it doesn't establish whether an answer is factually correct.

For a more comprehensive evaluation system, I'd like to explore:

- A curated dataset with expected answers.
- Retrieval precision and recall measurements.
- Answer correctness and relevance scoring.
- LLM-as-a-judge evaluation, calibrated against human reviews.
- Prompt injection and adversarial input testing.
- PII detection and handling.
- Evaluation thresholds to catch regressions during CI.

This project helped me explore an important part of AI engineering: evaluating not just whether an application produces an answer, but also whether its behavior is consistent, relevant and aligned with the expected rules.