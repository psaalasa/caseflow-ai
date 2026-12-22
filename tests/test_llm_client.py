
from types import SimpleNamespace

import pytest

from src import llm_client


class FakeGroqClient:
    """Mock Groq client for isolated unit tests."""

    def __init__(self, content="Test response"):
        self.content = content
        self.request_arguments = None

        self.chat = SimpleNamespace(
            completions=SimpleNamespace(
                create=self.create_completion
            )
        )

    def create_completion(self, **kwargs):
        self.request_arguments = kwargs

        return SimpleNamespace(
            choices=[
                SimpleNamespace(
                    message=SimpleNamespace(content=self.content),
                    finish_reason="stop",
                )
            ]
        )


def test_generate_response_returns_content(monkeypatch):
    fake_client = FakeGroqClient("  Caseflow works.  ")

    monkeypatch.setattr(
        llm_client,
        "get_groq_client",
        lambda: fake_client,
    )

    result = llm_client.generate_response(
        "You are a helpful assistant.",
        "Say hello.",
    )

    assert result == "Caseflow works."


def test_generate_response_uses_correct_model_parameters(monkeypatch):
    fake_client = FakeGroqClient()

    monkeypatch.setattr(
        llm_client,
        "get_groq_client",
        lambda: fake_client,
    )

    llm_client.generate_response(
        "System prompt",
        "User prompt",
        temperature=0.4,
        max_tokens=500,
    )

    arguments = fake_client.request_arguments

    assert arguments["model"] == llm_client.DEFAULT_MODEL
    assert arguments["temperature"] == 0.4
    assert arguments["reasoning_effort"] == "low"
    assert arguments["include_reasoning"] is False
    assert arguments["max_completion_tokens"] == 500


def test_generate_response_rejects_empty_system_prompt():
    with pytest.raises(ValueError, match="System prompt"):
        llm_client.generate_response("", "User prompt")


def test_generate_response_rejects_empty_user_prompt():
    with pytest.raises(ValueError, match="User prompt"):
        llm_client.generate_response("System prompt", "  ")


def test_generate_response_rejects_invalid_temperature():
    with pytest.raises(ValueError, match="Temperature"):
        llm_client.generate_response(
            "System prompt",
            "User prompt",
            temperature=3,
        )


def test_generate_response_rejects_invalid_max_tokens():
    with pytest.raises(ValueError, match="max_tokens"):
        llm_client.generate_response(
            "System prompt",
            "User prompt",
            max_tokens=0,
        )


def test_generate_response_rejects_empty_model():
    with pytest.raises(ValueError, match="Model"):
        llm_client.generate_response(
            "System prompt",
            "User prompt",
            model=" ",
        )


def test_generate_response_rejects_empty_llm_response(monkeypatch):
    fake_client = FakeGroqClient("")

    monkeypatch.setattr(
        llm_client,
        "get_groq_client",
        lambda: fake_client,
    )

    with pytest.raises(llm_client.LLMServiceError, match="no text"):
        llm_client.generate_response(
            "System prompt",
            "User prompt",
        )


def test_groq_client_rejects_missing_api_key(monkeypatch):
    monkeypatch.delenv("GROQ_API_KEY", raising=False)
    llm_client.get_groq_client.cache_clear()

    try:
        with pytest.raises(llm_client.LLMConfigurationError):
            llm_client.get_groq_client()
    finally:
        llm_client.get_groq_client.cache_clear()
