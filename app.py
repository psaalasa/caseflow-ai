
import logging

from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse

from src.investigation_engine import (
    InvestigationDataError,
    InvestigationEngineError,
    investigate_ticket,
)
from src.schemas import InvestigationResult

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(
    title="Caseflow AI API",
    description=(
        "AI-assisted customer support investigations "
        "with deterministic policy evaluation and evidence validation."
    ),
    version="1.0.0",
)


@app.get("/health", tags=["Health"])
def health_check():
    return {
        "status": "healthy",
        "service": "Caseflow AI",
    }


@app.post(
    "/investigate/{ticket_id}",
    response_model=InvestigationResult,
    tags=["Investigations"],
)
def investigate(ticket_id: str):
    try:
        result = investigate_ticket(ticket_id)
        return result

    except InvestigationDataError as exc:
        raise HTTPException(
            status_code=404,
            detail=str(exc),
        ) from exc

    except InvestigationEngineError as exc:
        logger.exception(
            "Investigation failed for ticket %s",
            ticket_id,
        )
        raise HTTPException(
            status_code=502,
            detail=str(exc),
        ) from exc

    except ValueError as exc:
        raise HTTPException(
            status_code=400,
            detail=str(exc),
        ) from exc

    except Exception as exc:
        logger.exception(
            "Unexpected error investigating ticket %s",
            ticket_id,
        )
        raise HTTPException(
            status_code=500,
            detail="An unexpected investigation error occurred.",
        ) from exc
