# shared/

4个 agent 共享的契约定义与通用工具。

## 设计原则

- **无状态**：不存储运行时状态，纯函数和类型定义。
- **框架无关**：不绑定特定 agent 的实现细节。
- **渐进填充**：初期可以空着，随着训练深入，把各 agent 中重复的逻辑搬进来。

## 子目录

- `schemas/`：数据契约（JSON Schema / TypeScript 接口 / Python dataclass）
- `tools/`：通用工具函数库
