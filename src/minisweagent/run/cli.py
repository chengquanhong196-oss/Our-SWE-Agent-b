import typer
import json
import os
from pathlib import Path
from rich.console import Console
from typing import Optional

from minisweagent.config.settings import AgentSettings
from minisweagent.environments.local import LocalEnvironment
from minisweagent.models.litellm_model import LitellmModel
from minisweagent.agents.default import DefaultAgent

app = typer.Typer(help="mini-swe-agent CLI: An autonomous agent framework.")
console = Console()

@app.command()
def run(
    task: str = typer.Argument(..., help="The task for the agent to complete."),
    model: str = typer.Option("gpt-4o", "--model", "-m", help="The LLM model to use."),
    step_limit: int = typer.Option(30, "--step-limit", "-s", help="Maximum steps to run."),
    cost_limit: float = typer.Option(10.0, "--cost-limit", "-c", help="Cost limit in USD."),
    output_dir: Path = typer.Option(Path("./trajectories"), "--output-dir", "-o", help="Directory to save trajectories.")
):
    """
    Run the mini-swe-agent on a given task.
    """
    settings = AgentSettings(
        model_name=model,
        limit_step=step_limit,
        limit_cost=cost_limit
    )

    console.print(f"[bold green]Starting Agent[/bold green] with model [bold cyan]{settings.model_name}[/bold cyan]")
    console.print(f"Task: [bold]{task}[/bold]\n")

    # Initialize Environment
    env = LocalEnvironment()

    # Initialize Model
    llm = LitellmModel(model_name=settings.model_name)

    # Initialize Agent
    agent = DefaultAgent(
        model=llm,
        env=env,
        system_prompt=settings.system_prompt,
        step_limit=settings.limit_step,
        cost_limit=settings.limit_cost
    )

    # Run the task
    result = agent.run(task)

    console.print(f"\n[bold green]Run Completed![/bold green]")
    console.print(f"Status: {result['status']}")
    console.print(f"Steps: {result['steps']}")
    console.print(f"Cost: ${result['cost']:.4f}")

    # Save Trajectory
    output_dir.mkdir(parents=True, exist_ok=True)
    trajectory_file = output_dir / "trajectory.json"
    agent.save_trajectory(str(trajectory_file))
    console.print(f"Trajectory saved to [bold cyan]{trajectory_file}[/bold cyan]")

if __name__ == "__main__":
    app()
