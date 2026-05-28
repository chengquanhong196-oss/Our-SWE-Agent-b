# Tasks: mini-swe-agent Core Implementation

**Feature**: [spec.md](spec.md) | **Plan**: [plan.md](plan.md)

## Phase 1: Infrastructure & Environment 层 (P0)
- [x] **Task 1.1**: 定义抽象基类 `src/minisweagent/environments/base.py`。
- [x] **Task 1.2**: 实现 `src/minisweagent/environments/local.py`。
    - [x] 封装 `subprocess.run`。
    - [x] 实现 10,000 字符强制截断逻辑（前 5k + 后 5k）。
    - [x] 捕获 `returncode`, `stdout`, `stderr`。

## Phase 2: Model 层与严格解析协议 (P0)
- [x] **Task 2.1**: 定义 `src/minisweagent/models/base.py`。
- [x] **Task 2.2**: 实现 `src/minisweagent/models/litellm_model.py`。
    - [x] 集成 `litellm.completion`。
    - [x] **核心重点**: 编写严格动作解析器（需同时支持 Tool-call 和 XML 块）。
    - [x] 实现“动作数 != 1 则抛出 FormatError”的逻辑。

## Phase 3: Agent 核心状态机 (P0)
- [x] **Task 3.1**: 实现 `src/minisweagent/agents/default.py`。
    - [x] 编写核心循环：`MODEL -> PARSE -> EXECUTE -> OBSERVE`。
    - [x] 实现提交闸门：检查 `returncode == 0` 后才处理提交标记。
    - [x] 实现步数上限 (Step Limit) 和成本上限 (Cost Limit) 检查。
- [x] **Task 3.2**: 轨迹记录实现，支持保存为 JSON 格式。

## Phase 4: CLI 与配置管理 (P1)
- [x] **Task 4.1**: 使用 Pydantic 定义 `src/minisweagent/config/settings.py`。
- [x] **Task 4.2**: 使用 Typer 实现 `src/minisweagent/run/cli.py`。
    - [x] 添加 `--help` 安全提示。
    - [x] 命令行参数绑定（model, task, yolo 等）。

## Phase 5: 验证与验收测试 (P0)
- [x] **Task 5.1**: 编写针对解析器的单元测试（0 动作、2 动作、冲突动作场景）。
- [x] **Task 5.2**: 运行典型的“成功提交”和“失败拦截”冒烟测试。