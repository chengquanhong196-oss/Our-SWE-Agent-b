from pydantic import BaseModel, Field
from typing import Optional

class AgentSettings(BaseModel):
    model_name: str = Field(
        default="gpt-4o",
        description="The name of the LLM model to use."
    )
    api_key: Optional[str] = Field(
        default=None,
        description="API key for the LLM provider. Will fallback to environment variables if not set."
    )
    limit_cost: float = Field(
        default=10.0,
        description="Maximum allowed cost (in USD) for the agent run."
    )
    limit_step: int = Field(
        default=30,
        description="Maximum number of steps the agent can take."
    )
    system_prompt: str = Field(
        default="You are an autonomous AI Agent. Use bash tools to solve the task. You MUST output your command inside a ```mswea_bash_command ... ``` format block. When you are done, run the command 'echo COMPLETE_TASK_AND_SUBMIT_FINAL_OUTPUT' to finish.",
        description="The system prompt defining the agent's behavior."
    )
