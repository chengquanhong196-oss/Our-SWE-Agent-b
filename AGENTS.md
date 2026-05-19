# AGENTS.md — 项目约定与速查

## 构建与验证

| 操作 | 命令 |
|------|------|
| 安装根依赖 | `pnpm install` |
| 运行共享层测试 | `pnpm test:shared` |
| 运行全部 agent 测试 | `pnpm test:agents` |
| 运行训练场评分 | `pnpm test:arena` |
| Lint 全仓库 | `pnpm lint` |

> 注：每个 agent 子项目自行决定技术栈（Python/Node/Rust 等），但根目录统一使用 pnpm 管理脚本和共享依赖。

## 目录约定

- `agents/<name>/`：每个 agent 的独立项目。内部结构自行决定，但 **必须包含 `README.md` 说明启动方式**。
- `arena/tasks/<id>.md`：每个任务一个 Markdown 文件，包含场景描述、期望修复、验收标准。
- `arena/templates/`：Issue / PR 模板，供 GitHub 和脚本使用。
- `shared/schemas/`：跨 agent 的 JSON Schema 或 TypeScript 类型定义。
- `shared/tools/`：任何 agent 都可以导入的通用工具函数。
- `scripts/`：编排脚本（如 `dispatch-task.js` 负责把任务分发给指定 agent）。

## 技术决策

- **包管理器**：根目录用 `pnpm`，agent 子项目可自选 `pip` / `poetry` / `npm`。
- **CI/CD**：根目录 `.github/workflows/ci.yml` 负责运行共享层测试；各 agent 可自建子 workflow。
- **Git 策略**：
  - `main` 分支受保护，所有变更通过 PR。
  - PR 必须至少 1 人 Review（不能自己合自己的）。
  - Issue/PR 标题遵循 `arena/templates/` 中的前缀规范。

## 已知约束

- 各 agent 可能使用不同 LLM 后端（OpenAI、Claude、本地模型等），通过 `shared/tools/llm-client.ts` 统一接口，但实现可替换。
- 训练场评分脚本（`arena/judge/`）要求 Python 3.10+，因为它依赖 `ast` 解析和 `tree-sitter`。
