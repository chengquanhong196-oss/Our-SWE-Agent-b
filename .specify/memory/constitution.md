# mini-swe-agent Constitution

## Core Principles

### I. Strict Action Protocol (Single Action Policy)
Agent 必须严格遵循“单步单动作”协议。在解析模型输出时，如果识别到 0 个动作或超过 1 个动作（包括 tool-call 与文本块冲突的情况），系统必须立即停止执行并抛出 ``FormatError``。严禁 Agent 在多个候选动作间进行静默选择或合并执行。

### II. Output Observability & Truncation
为了保证上下文的高效使用和防止内存污染，观测输出（Observation）必须受到严格监控。当渲染后的输出内容长度超过 10,000 字符时，必须强制执行截断规则：保留前 5,000 字符和后 5,000 字符，并在中间注明省略的字符数量。

### III. Execution Safety & Submission Gate
安全性是核心底线。系统必须识别提交标记（如 ``COMPLETE_TASK_AND_SUBMIT_FINAL_OUTPUT``）。只有当命令执行的返回码 ``returncode == 0`` 且输出符合提交格式时，才允许进入 ``SUBMITTED`` 状态。如果执行返回码非 0，即使模型输出了提交标记，系统也必须拒绝提交。

### IV. Standardized Three-Layer Architecture
项目采用严格的三层解耦架构：
- **Agent 层**: 负责核心决策逻辑、状态追踪及对话管理。
- **Model 层**: 负责 LLM 调用适配、响应解析及协议转换。
- **Environment 层**: 负责命令的具体执行（如本机 subprocess 或 Docker 沙箱）。

### V. Local-First Development with Caution
默认环境下 Agent 在本机执行，操作者需明确已知 Shell 生成可能带来的环境变更风险。README 和 CLI --help 必须包含显著的安全风险警示。禁止在代码中硬编码任何敏感密钥或凭据。

## Technical Stack & Constraints

- **Language**: Python 3.10+
- **Environment**: 支持本机 subprocess，并可选支持 Docker。
- **Configuration**: YAML + Jinja2 (StrictUndefined)，支持多源递归合并。
- **Logging**: 轨迹记录必须采用标准 JSON 格式，包含角色、内容及时间戳。

## Development Workflow

1. 所有功能开发必须先更新 ``spec.md``。
2. 模型适配层必须同时兼容 tool-call 模式与文本块协议。
3. 必须通过最低集验收测试，确保解析冲突时不会导致非预期执行。

## Governance

本宪法文件是 mini-swe-agent 开发的核心指导准则。所有 Pull Request 和功能实现都必须经过针对宪法原则的对齐检查。修订此宪法需要记录变更理由和版本号。

**Version**: 1.0.0 | **Ratified**: 2026-05-13 | **Last Amended**: 2026-05-13