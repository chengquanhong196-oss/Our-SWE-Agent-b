import re
from typing import Dict, Any, List
import litellm
from .base import BaseModel

# 自定义解析异常
class FormatError(Exception):
    pass

class LitellmModel(BaseModel):
    """
    基于 litellm 的模型调用层，实现宪法原则一：单步单动作协议。
    """
    def __init__(self, model_name: str = "gpt-4o", model_kwargs: dict = None):
        self.model_name = model_name
        self.model_kwargs = model_kwargs or {}

    def query(self, messages: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        调用 LLM，并在 extra 字段中返回 actions 列表和计算成本。
        """
        try:
            # 执行 API 调用
            response = litellm.completion(
                model=self.model_name,
                messages=messages,
                **self.model_kwargs
            )
            
            msg_obj = response.choices[0].message
            content = msg_obj.content or ""
            
            # 使用 litellm 内置方法计算单次调用的费用
            try:
                cost = litellm.cost_calculator.completion_cost(response)
            except Exception:
                cost = 0.0

            # 核心：严格提取且只能拥有一个合法动作
            try:
                actions = self._strict_parse_actions(msg_obj)
                parse_error = ""
            except FormatError as e:
                actions = []
                parse_error = f"[FormatError] {str(e)}"
            
            return {
                "role": msg_obj.role,
                "content": content,
                "extra": {
                    "actions": actions,
                    "cost": cost,
                    "parse_error": parse_error,
                    "raw_tool_calls": [t.model_dump() for t in (msg_obj.tool_calls or [])]
                }
            }

        except Exception as e:
            return {
                "role": "assistant",
                "content": f"LLM API Error: {str(e)}",
                "extra": {"actions": [], "cost": 0.0, "parse_error": "API Error"}
            }

    def _strict_parse_actions(self, message_obj) -> List[Dict[str, Any]]:
        """
        宪法保障：必须且恰好解析出1个且仅1个合法动作块。
        支持 Tool-call 与 文本块，但二者不可混用。
        """
        potential_actions = []

        # 1. 检查是否存在 Tool-call
        if getattr(message_obj, "tool_calls", None):
            for tc in message_obj.tool_calls:
                # 假设预定义的函数名就叫 bash 或者 run_command
                if tc.type == "function" and tc.function.name in ["bash", "mswea_bash_command"]:
                    # 解析其参数（简化起见，返回整个参数字符串等待 Agent 层清洗，或者直接使用 arguments 字典）
                    potential_actions.append({
                        "type": "tool_call",
                        "command": tc.function.arguments,
                        "tool_call_id": tc.id
                    })

        # 2. 检查文本协议（Fence block 或是 XML tags）
        content = message_obj.content or ""
        
        # 正则检查围栏: ```mswea_bash_command ... ```
        fence_pattern = r"```mswea_bash_command\s*(.*?)\s*```"
        fence_matches = re.finditer(fence_pattern, content, re.DOTALL)
        for match in fence_matches:
            potential_actions.append({
                "type": "bash",
                "command": match.group(1).strip()
            })
            
        # 正则检查 XML 围栏: <mswea_bash_command> ... </mswea_bash_command> 或 </>
        xml_pattern = r"<mswea_bash_command>(.*?)</(?:mswea_bash_command|)?>"
        xml_matches = re.finditer(xml_pattern, content, re.DOTALL)
        for match in xml_matches:
            potential_actions.append({
                "type": "bash",
                "command": match.group(1).strip()
            })

        # 3. 严格仲裁机制：必须 == 1
        num_actions = len(potential_actions)
        
        if num_actions == 0:
            raise FormatError("Failed to parse any valid shell command or tool-call from output.")
            
        if num_actions > 1:
            raise FormatError(f"Protocol violation: Detected {num_actions} commands. You must output exactly ONE command per turn.")
            
        # 确保如果是 text pattern 则不能有未经捕捉的杂乱工具调用并行存在
        action = potential_actions[0]
        if action["type"] == "bash" and getattr(message_obj, "tool_calls", None):
            raise FormatError("Protocol violation: Mixed text protocol blocks and tool-calls simultaneously. Choose ONLY ONE method.")

        return [action]
