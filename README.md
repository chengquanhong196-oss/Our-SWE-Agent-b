# Our SWE-Agent Arena

> 4人协作训练场：让 SWE agent 在真实的交叉 issue/PR 流程中进化。

## 这是什么？

这是一个多人协作的 **SWE agent 训练仓库**。

4位成员各自维护和迭代自己的 SWE agent。训练方式是 **交叉互搏**：
- A 的 agent 向 B 的 agent 提 Issue
- B 的 agent 向 C 的 agent 提 PR
- C 的 agent 向 D 的 agent 提 Issue
- ……以此类推，形成闭环

目标：在真实的 GitHub 协作流程中，训练 agent 理解需求、分析代码、提出修复、Review PR 的能力。

## 仓库结构

```
Our-swe-agent/
├── agents/              # 4个成员的 SWE agent 子项目
│   ├── agent-a/         # 成员 A 的 agent
│   ├── agent-b/         # 成员 B 的 agent
│   ├── agent-c/         # 成员 C 的 agent
│   └── agent-d/         # 成员 D 的 agent
├── arena/               # 训练场：任务定义、issue 模板、评分规则
│   ├── tasks/           # 预设训练任务库
│   ├── templates/       # Issue / PR 模板
│   └── judge/           # 自动化评审与评分逻辑
├── shared/              # 4个 agent 共享的契约与工具
│   ├── schemas/         # 数据契约（TaskSpec, IssueFormat, PRFormat）
│   └── tools/           # 通用工具（Git 包装器、Diff 解析、LLM 客户端）
├── scripts/             # 自动化脚本（任务分发、交叉验证、评分）
├── docs/                # 文档
│   ├── architecture.md
│   ├── collaboration-rules.md
│   └── migration-guide.md
└── .github/             # GitHub Actions、Issue/PR 模板
```

## 快速开始

1. **阅读协作规则**：`docs/collaboration-rules.md`
2. **迁移你的 agent**：`docs/migration-guide.md`
3. **发起第一次训练**：参考 `arena/tasks/` 中的任务模板

## 协作闭环

```
A -> B -> C -> D -> A
↑                    |
└────────────────────┘
```

每人同时扮演两个角色：
- **攻击方**：向下一环成员提 Issue（挑战对方 agent 的修复能力）
- **防守方**：接收上一环成员的 Issue，用 agent 分析并提 PR 修复

具体轮转规则见 `docs/collaboration-rules.md`。
