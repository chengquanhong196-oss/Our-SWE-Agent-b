import json
from pathlib import Path
from typing import Dict, Any, List, Optional
from .base import BaseAgent
from ..models.base import BaseModel
from ..environments.base import BaseEnvironment


class DefaultAgent(BaseAgent):
    """
    mini-swe-agent 核心代理：维持状态机并充当防线（安全提交闸门）。
    """
    
    # 终态集
    STATE_RUNNING = "RUNNING"
    STATE_SUBMITTED = "SUBMITTED"
    STATE_LIMIT_STEP = "LIMIT_STEP"
    STATE_LIMIT_COST = "LIMIT_COST"
    STATE_ERROR = "ERROR"

    SUBMIT_MARKER = "COMPLETE_TASK_AND_SUBMIT_FINAL_OUTPUT"

    def __init__(
        self,
        model: BaseModel,
        env: BaseEnvironment,
        system_prompt: str = "You are an autonomous AI Agent. Use bash tools to solve the task.",
        step_limit: int = 30,
        cost_limit: float = 10.0
    ):
        self.model = model
        self.env = env
        self.system_prompt = system_prompt
        self.step_limit = step_limit
        self.cost_limit = cost_limit
        
        self.messages: List[Dict[str, Any]] = []
        self.n_steps = 0
        self.total_cost = 0.0
        self.state = self.STATE_RUNNING

        from rich.console import Console
        self.console = Console()

    def run(self, task: str) -> Dict[str, Any]:
        """
        核心运行循环: MODEL -> PARSE -> EXECUTE -> OBSERVE
        """
        # 初始化系统及任务消息
        self.messages.append({"role": "system", "content": self.system_prompt})
        self.messages.append({"role": "user", "content": f"Task: {task}"})

        while self.state == self.STATE_RUNNING:
            if self.n_steps >= self.step_limit:
                self.state = self.STATE_LIMIT_STEP
                break
            if self.total_cost >= self.cost_limit:
                self.state = self.STATE_LIMIT_COST
                break

            self.n_steps += 1

            # 1. MODEL -> PARSE
            response = self.model.query(self.messages)
            
            # Print model action
            content = response.get("content", "")
            if content:
                self.console.print("\n[bold blue]\U0001f916 Model Thought & Action:[/bold blue]")
                self.console.print(content)
            
            # 记录花销
            extra = response.get("extra", {})
            self.total_cost += extra.get("cost", 0.0)
            
            # 保存模型的完整输出至历史
            self.messages.append(response)

            # 检查是否有协议解析失败 (0 或 >1 动作)
            parse_error = extra.get("parse_error", "")
            if parse_error:
                self.console.print(f"[bold red]\u26a0\ufe0f Parse Error:[/bold red] {parse_error}")
                # 触发 FormatError 则直接作为 OBSERVE 回传，不流转到 EXECUTE
                self.messages.append({
                    "role": "user", 
                    "content": f"OBSERVATION (FormatError): {parse_error}\nPlease correct your format output exactly ONE valid command block."
                })
                continue

            actions = extra.get("actions", [])
            if not actions:
                continue # 理论上不会走到这里，因为没有 actions 必然有 parse_error
                
            action = actions[0]
            cmd = action.get("command", "")

            # 2. EXECUTE
            env_result = self.env.execute(cmd)
            stdout_stderr = env_result.get("output", "")
            returncode = env_result.get("returncode", -1)

            # Print observation
            self.console.print(f"\n[bold yellow]\U0001f441\ufe0f Observation (return code: {returncode}):[/bold yellow]")
            self.console.print(stdout_stderr)

            # 3. 安全提交闸门 (SUBMISSION GATE)
            if self.SUBMIT_MARKER in stdout_stderr:
                # 检查首行是否包含标志 (按宪法要求：首行或者包含)
                if returncode == 0:
                    self.state = self.STATE_SUBMITTED
                    # 可以选择在这里把结果清洗保留并跳出
                    self.messages.append({
                        "role": "user",
                        "content": f"OBSERVATION: Task submitted successfully."
                    })
                    break
                else:
                    # 拦截：returncode 非 0
                    self.messages.append({
                        "role": "user",
                        "content": f"OBSERVATION (Submission Rejected): You attempted to submit, but returncode was {returncode}. Submissions require successful command execution (returncode == 0). Fix errors and try again.\nOUTPUT:\n{stdout_stderr}"
                    })
                    continue

            # 4. OBSERVE (常规输出)
            obs_msg = f"OBSERVATION [returncode: {returncode}]:\n{stdout_stderr}"
            self.messages.append({"role": "user", "content": obs_msg})

        return {
            "status": self.state,
            "steps": self.n_steps,
            "cost": self.total_cost,
            "messages": self.messages
        }

    def save_trajectory(self, path: str):
        """轨迹留存支持"""
        history = {
            "metadata": {
                "status": self.state,
                "steps": self.n_steps,
                "cost": self.total_cost
            },
            "messages": self.messages
        }
        with open(path, "w", encoding="utf-8") as f:
            json.dump(history, f, ensure_ascii=False, indent=2)
