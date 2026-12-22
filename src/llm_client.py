
import logging
import os
from functools import lru_cache

from dotenv import load_dotenv
from groq import (
    Groq,
    APIConnectionError,
    APIStatusError,
    RateLimitError,
)

logger = logging.getLogger(__name__)

load_dotenv()

DEFAULT_MODEL = "openai/gpt-oss-120b"


class LLMConfigurationError(Exception):
    """Raised when the LLM client is not configured correctly."""


class LLMServiceError(Exception):
    """Raised when communication with the LLM provider fails."""


@lru_cache(maxsize=1)
def get_groq_client() -> Groq:
    """Create and cache the Groq client."""

    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise LLMConfigurationError(
            "GROQ_API_KEY is missing. Add it to your .env file."
        )

    return Groq(api_key=api_key)


def generate_response(
    system_prompt: str,
    user_prompt: str,
    model: str = DEFAULT_MODEL,
    temperature: float = 0.2,
    max_tokens: int = 1500,
) -> str:
    """Generate a text response using the Groq API."""

    if not isinstance(system_prompt, str) or not system_prompt.strip():
        raise ValueError("System prompt cannot be empty.")

    if not isinstance(user_prompt, str) or not user_prompt.strip():
        raise ValueError("User prompt cannot be empty.")

    if not 0 <= temperature <= 2:
        raise ValueError("Temperature must be between 0 and 2.")

    if not isinstance(max_tokens, int) or isinstance(max_tokens, bool) or max_tokens < 1:
        raise ValueError("max_tokens must be a positive integer.")

    if not isinstance(model, str) or not model.strip():
        raise ValueError("Model cannot be empty.")

    client = get_groq_client()

    try:
        completion = client.chat.completions.create(
            model=model,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
            temperature=temperature,
            reasoning_effort="low",
            include_reasoning=False,
            max_completion_tokens=max_tokens,
        )

        choice = completion.choices[0]
        content = choice.message.content

        if not content or not content.strip():
            logger.error(
                "Groq returned empty content. Finish reason: %s",
                choice.finish_reason,
            )
            raise LLMServiceError(
                f"Groq returned no text. Finish reason: {choice.finish_reason}"
            )

        return content.strip()

    except LLMServiceError:
        raise

    except (APIConnectionError, APIStatusError, RateLimitError) as exc:
        logger.exception("Groq API request failed.")
        raise LLMServiceError(
            "Unable to generate a response using the LLM provider."
        ) from exc
