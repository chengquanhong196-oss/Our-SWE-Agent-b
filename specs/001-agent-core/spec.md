# Feature Specification: mini SWE agent

**Feature Branch**: `mini-swe-agent-core`
**Created**: 2026-05-12
**Status**: Draft
**Input**: Original `prompt.md` details

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Local Shell Execution Loop (Priority: P1)
作为开发者或研究研，我希望能够通过CLI启动Agent并给予目标任务，以便于Agent能够自动通过（模型 -> 解析 -> 执行 -> 观测写回）的闭环在本机执行操作。
**Why this priority**: 这是整个工具的核心能力基础。
**Independent Test**: 给定一个简单的Bash任务，系统能够正确解析命令并执行，捕获退出码与标准输出，反馈给模型。
**Acceptance Scenarios**:
1. **Given** 助手输出合法的、单一的Shell执行动作，**When** 系统进行解析时，**Then** 正确提取一条可执行命令，交由系统在本机环境中执行并返回输出记录。

### User Story 2 - Strict Action Protocol Enforcement (Priority: P1)
作为工具的维护者，我希望能强制执行严格的动作协议，以便防止由于模型输出混乱带来的灾难性执行。
**Why this priority**: 系统的安全性与确定性极大依赖于动作解析的准确性。
**Independent Test**: 确保系统在解析出0个、或者>1个动作时抛出FormatError。
**Acceptance Scenarios**:
1. **Given** 模型同时返回了tool-call和纯文本动作时，**When** 系统解析命令，**Then** 触发 FormatError，不执行任何操作并反馈给模型。
2. **Given** 模型输出多个动作选项，**When** 系统读取时，**Then** 拒绝自动合并与静默选择分支并直接报错。

### Edge Cases
- 当执行环境中模型输出执行的命令超时或引起严重问题时如何处理？
- 当返回的观测输出超出 `10000` 字符的最大阈值时如何被截断？
- 当模型在非零返回码 (returncode != 0) 阶段企图发出提交（COMPLETE_TASK_AND_SUBMIT_FINAL_OUTPUT）操作时如何处理？

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: 必须实现闭环状态机 `MODEL -> PARSE -> (CONFIRM) -> EXECUTE -> OBSERVE -> 检查上限`，直到达成中止条件。
- **FR-002**: 必须提供人工确认模式 (confirm) 和全自动模式 (yolo)，中断时需尽力保留并保存轨迹 JSON 文件。
- **FR-003**: 必须支持 Tool-call 模式和纯文本模式，并且两类模式不可混合命中。
- **FR-004**: 当提取不到动作或多于一个动作时，直接构造 FormatError 返回模型重试流。
- **FR-005**: `OVERALL_OUTPUT` 包含首行标记 `COMPLETE_TASK_AND_SUBMIT_FINAL_OUTPUT` 并且 `returncode == 0` 才允许提交 (SUBMITTED) 阶段成功。
- **FR-006**: CLI 需涵盖核心参数（模型、环境、智能体配置、cost_limit 等），且 `--help` 必须清晰标注本机 Shell 副作用的风险。
- **FR-007**: 观测模板需对超过 10000 长度的输出作自动截断（保留前5000+后5000，其余提示省略）。
- **FR-008**: 对于轨迹（Trajectory）记录，要求具备基于步骤的 Textual 检查器（TUI 工具检查 JSON 记录）。

### Key Entities
- **Trajectory (轨迹)**: 包含了模型完整的对话回合（messages, role/content）与时间戳信息、关联绑定的 tool_call_id 。
- **State Machine (状态机)**: 控制智能体执行所在阶段（解析失败、限制成本、中止等）。

## Success Criteria *(mandatory)*

### Measurable Outcomes
- **SC-001**: 动作解析覆盖率100%，做到 0假阳性 执行恶意叠加命令。
- **SC-002**: 观测输出截断机制稳定生效，超长输出不造成JSON解析和内存OOM故障。
- **SC-003**: 提供自动化验收测试（最低集），针对 0 个动作、2 个动作及 tool+text 冲突等场景稳定抛出异常且阻止执行流。

## Assumptions
- 当前本机环境具有 Python 子进程及终端执行权限。
- 未配置额外后端的场合，操作者授权通过本机 subprocess 方式来调用命令。
