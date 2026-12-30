"""OpenAI client routing, without network access."""

from types import SimpleNamespace
from unittest.mock import patch

from python_a2a import OpenAIA2AClient


@patch("python_a2a.client.llm.openai.OpenAI")
def test_custom_base_url_reaches_chat_client(openai):
    client = OpenAIA2AClient(
        api_key="test",
        model="team/chat",
        base_url="http://localhost:8000/v1",
    )
    openai.assert_called_once_with(api_key="test", base_url="http://localhost:8000/v1")
    create = openai.return_value.chat.completions.create
    message = SimpleNamespace(content="Hello", tool_calls=None, function_call=None)
    create.return_value = SimpleNamespace(choices=[SimpleNamespace(message=message)])

    assert client.ask("Hi") == "Hello"
    assert create.call_args.kwargs["model"] == "team/chat"


@patch("python_a2a.client.llm.openai.OpenAI")
def test_positional_arguments_keep_sdk_defaults(openai):
    client = OpenAIA2AClient("test", "old-model", 0.2, "Be brief", [])
    openai.assert_called_once_with(api_key="test")
    assert client.system_prompt == "Be brief"
    assert client.functions == []
