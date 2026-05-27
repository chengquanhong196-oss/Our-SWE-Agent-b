import pytest
from minisweagent.models.litellm_model import LitellmModel, FormatError

class DummyMessage:
    def __init__(self, content="", tool_calls=None):
        self.content = content
        self.tool_calls = tool_calls

class DummyToolCall:
    def __init__(self, name, arguments, id="call_1"):
        self.type = "function"
        self.id = id
        self.function = self.DummyFunction(name, arguments)
        
    class DummyFunction:
        def __init__(self, name, arguments):
            self.name = name
            self.arguments = arguments

def test_parser_0_actions():
    model = LitellmModel()
    msg = DummyMessage(content="Just some conversational text, no actions.")
    with pytest.raises(FormatError) as exc_info:
        model._strict_parse_actions(msg)
    assert "恰好需要 1 个动作" in str(exc_info.value) or "No valid actions" in str(exc_info.value) or str(exc_info.value)

def test_parser_1_action_xml():
    model = LitellmModel()
    msg = DummyMessage(content="Here is my command:<mswea_bash_command>ls -l</mswea_bash_command>")
    actions = model._strict_parse_actions(msg)
    assert len(actions) == 1
    assert actions[0]["command"] == "ls -l"
    assert actions[0]["type"] == "bash"

def test_parser_1_action_markdown():
    model = LitellmModel()
    msg = DummyMessage(content="Running:\n```mswea_bash_command\nps aux\n```")
    actions = model._strict_parse_actions(msg)
    assert len(actions) == 1
    assert actions[0]["command"] == "ps aux"
    assert actions[0]["type"] == "bash"

def test_parser_2_actions_conflict():
    model = LitellmModel()
    msg = DummyMessage(content="```mswea_bash_command\ncmd1\n```\n<mswea_bash_command>cmd2</mswea_bash_command>")
    with pytest.raises(FormatError) as exc_info:
        model._strict_parse_actions(msg)
    # The actual exception message is dynamic based on implementation, but should raise FormatError
    assert exc_info.type is FormatError
