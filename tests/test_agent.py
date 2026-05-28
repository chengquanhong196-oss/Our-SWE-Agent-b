import pytest
from minisweagent.agents.default import DefaultAgent
from minisweagent.environments.base import BaseEnvironment
from minisweagent.models.base import BaseModel

class DummyMockEnvironment(BaseEnvironment):
    def __init__(self):
        self.mock_returncode = 0
        self.mock_output = "COMPLETE_TASK_AND_SUBMIT_FINAL_OUTPUT\nDone!"

    def execute(self, command: str) -> dict:
        return {
            "output": self.mock_output,
            "returncode": self.mock_returncode
        }

class DummyMockModel(BaseModel):
    def __init__(self):
        self.call_count = 0
        self.actions = [{"command": "echo COMPLETE_TASK_AND_SUBMIT_FINAL_OUTPUT"}]
        self.parse_error = ""

    def query(self, messages: list) -> dict:
        self.call_count += 1
        return {
            "role": "assistant",
            "content": "Running command",
            "extra": {
                "actions": self.actions,
                "cost": 0.01,
                "parse_error": self.parse_error,
            }
        }

def test_agent_successful_submission():
    env = DummyMockEnvironment()
    env.mock_returncode = 0
    env.mock_output = "COMPLETE_TASK_AND_SUBMIT_FINAL_OUTPUT"

    model = DummyMockModel()
    
    agent = DefaultAgent(model=model, env=env)
    result = agent.run("test task")
    
    assert result["status"] == "SUBMITTED"
    assert result["steps"] == 1

def test_agent_failed_interception():
    # If returncode is non-zero, it should reject submission, loop again.
    env = DummyMockEnvironment()
    env.mock_returncode = 1  # Reject
    env.mock_output = "COMPLETE_TASK_AND_SUBMIT_FINAL_OUTPUT"
    
    model = DummyMockModel()
    
    agent = DefaultAgent(model=model, env=env, step_limit=2)
    result = agent.run("test task")
    
    assert result["status"] == "LIMIT_STEP"
    assert result["steps"] == 2
    
def test_agent_format_error_correction():
    env = DummyMockEnvironment()
    model = DummyMockModel()
    model.parse_error = "[FormatError] Invalid format"
    model.actions = []
    
    agent = DefaultAgent(model=model, env=env, step_limit=1)
    result = agent.run("test format error")
    
    assert result["status"] == "LIMIT_STEP"
    assert result["steps"] == 1
    # Check if observation was pushed to messages
    last_msg = result["messages"][-1]
    assert "FormatError" in last_msg["content"]
