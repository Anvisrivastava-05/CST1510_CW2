from unittest.mock import MagicMock
from app_model.ai import ask_ai


def test_ask_ai_returns_answer():
    client = MagicMock()
    client.chat.completions.create.return_value.choices = [
        MagicMock(message=MagicMock(content="fake answer"))
    ]

    reply = ask_ai("What is an earthquake?", client=client)

    assert reply == "fake answer"