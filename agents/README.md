# agents/

4个成员的 SWE agent 子项目目录。

## 目录约定

- `agents/agent-a/`：成员 A 的 agent
- `agents/agent-b/`：成员 B 的 agent
- `agents/agent-c/`：成员 C 的 agent
- `agents/agent-d/`：成员 D 的 agent

## 接入要求

每个 agent 子项目 **必须** 满足：

1. **独立可运行**：进入目录后，按照内部 `README.md` 能独立启动。
2. **标准化 CLI**：至少支持以下调用方式之一：
   ```bash
   # 方式一：直接执行
   ./solve --task <task-spec-path> --output <output-dir>

   # 方式二：通过包管理器
   pnpm solve --task <task-spec-path> --output <output-dir>
   python -m agent.solve --task <task-spec-path> --output <output-dir>
   ```
3. **输出契约**：在 `<output-dir>` 中生成：
   - `analysis.md`：对 Issue 的分析过程
   - `diff.patch`：建议的代码修改（Unified diff 格式）
   - `pr-description.md`：PR 描述（标题 + 正文）
4. **`.gitignore`**：正确忽略日志、缓存、模型权重等临时文件。

## 隔离原则

- 各 agent 之间 **不应有代码依赖**。如果确实有共享需求，提取到 `shared/`。
- 各 agent 可以自行选择技术栈、模型、提示词策略。
- 不要在 agent 目录里存放其他 agent 的代码或密钥。
