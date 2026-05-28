# Implementation Plan: mini-swe-agent Core

**Branch**: `001-agent-core` | **Date**: 2026-05-13 | **Spec**: [spec.md](spec.md)

## Summary
实现 mini-swe-agent 的核心闭环逻辑：MODEL -> PARSE -> EXECUTE -> OBSERVE。采用三层解耦架构，严格执行宪法中的单动作协议和安全闸门规则。

## Technical Context
- **Tech Stack**: Python 3.10+
- **Key Libraries**: 
  - `litellm`: 统一 LLM API 调用。
  - `typer`: CLI 交互与参数解析。
  - `pydantic`: 配置与轨迹数据的类型校验。
  - `subprocess`: 执行本地环境命令。
  - `jinja2`: 提示词模板渲染。

## 三层架构接口定义

### 1. Model 层 (models/litellm_model.py)
**职责**: 处理提示词渲染、LLM 通信、严格解析动作。
- `query(messages: list[Dict]) -> Dict`: 包含 `content` 和 `extra (actions, cost)`。
- **严格解析逻辑**: 
  - 必须识别 Tool-call 和 XML/Markdown 语法。
  - 获取动作数 != 1 时返回 `FormatError`。

### 2. Environment 层 (environments/local_env.py)
**职责**: 执行 Shell 命令，捕获输出与异常。
- `execute(command: str) -> Dict`: 返回 `stdout`, `stderr`, `returncode`。
- **截断规则**: 对 `stdout` 超过 10000 字符进行前后保留截断。

### 3. Agent 层 (agents/default_agent.py)
**职责**: 编排 Model 和 Environment，管理消息历史与状态转换。
- `run(task: str)`: 核心循环。
- **安全闸门**: 校验 `returncode == 0` 后方可处理 `COMPLETE_TASK_AND_SUBMIT_FINAL_OUTPUT`。

## Project Structure
```text
src/minisweagent/
├── agents/
│   ├── base.py
│   └── default.py         # 核心状态机实现
├── models/
│   ├── base.py
│   └── litellm_model.py   # 严格协议解析实现
├── environments/
│   ├── base.py
│   └── local.py           # subprocess 封装与截断逻辑
├── run/
│   └── cli.py             # Typer 入口
└── config/
    └── settings.py        # Pydantic 配置
```

## Complexity Tracking
- **High Risk**: 严格动作解析器的正则匹配（需覆盖多样化的模型输出格式）。
- **High Risk**: 多轮对话中的上下文截断与成本累计逻辑。

## Tasks Breakdown
1. [ ] 环境层：实现 ``LocalEnvironment`` 与输出截断逻辑。
2. [ ] 模型层：基于 ``litellm`` 实现 ``Model`` 并编写严格解析器。
3. [ ] 代理层：实现核心循环与提交安全闸门。
4. [ ] CLI层：使用 ``typer`` 包装启动入口。