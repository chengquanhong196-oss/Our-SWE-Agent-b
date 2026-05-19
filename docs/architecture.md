# 架构设计

## 设计目标

1. **独立演化**：4个 agent 可以各自迭代技术栈，互不阻塞。
2. **可编排的协作**：通过一个中心化的训练场（arena）定义任务、生成 Issue、评审 PR，避免协作规则散落在各处。
3. **可复用的基础设施**：把通用工具、契约定义、LLM 抽象层提取到 `shared/`，减少重复建设。

## 分层架构

```
┌─────────────────────────────────────────┐
│              编排层 (Orchestrator)        │
│   scripts/dispatch-task.js              │
│   arena/judge/                          │
│   职责：任务分发、结果收集、评分排名      │
└─────────────────────────────────────────┘
                    │
        ┌───────────┼───────────┐
        ▼           ▼           ▼
┌───────────┐ ┌───────────┐ ┌───────────┐
│  Agent A  │ │  Agent B  │ │  Agent C  │ ...
│  agents/  │ │  agents/  │ │  agents/  │
│  agent-a/ │ │  agent-b/ │ │  agent-c/ │
└───────────┘ └───────────┘ └───────────┘
        │           │           │
        └───────────┼───────────┘
                    ▼
┌─────────────────────────────────────────┐
│           共享层 (Shared)                │
│  shared/schemas/    — 数据契约           │
│  shared/tools/      — 通用工具           │
│  arena/templates/   — Issue/PR 模板     │
│  arena/tasks/       — 训练任务库         │
└─────────────────────────────────────────┘
```

## 核心概念

### 1. Agent 子项目（agents/）

每个目录是一个完整的、可独立运行的 SWE agent 项目。

- 内部结构自主决定。
- 唯一约束：**必须实现一个 CLI 接口**，接收一个 task spec（JSON），输出一个 PR 描述（Markdown）或修复后的文件路径。
- 推荐接口签名：
  ```bash
  agent-a solve --task arena/tasks/T001.md --output ./out/
  ```

### 2. 训练场（arena/）

**tasks/**：每个任务是一份 Markdown，描述一个具体的 bug 或需求场景。

```markdown
# T001: 数组越界导致的崩溃

## 场景
目标仓库：`agents/agent-b`
文件：`src/utils/parser.py`
问题：当输入为空数组时，`parse_items` 会访问 `items[0]` 导致 IndexError。

## 期望修复
- 添加空数组检查
- 返回合理的默认值

## 验收标准
- [ ] 空数组输入不再崩溃
- [ ] 单元测试覆盖该场景
- [ ] 代码 diff 不超过 5 行
```

**judge/**：自动化评审逻辑。接收一个 PR diff，根据验收标准打分。

**templates/**：标准化的 Issue/PR 模板，确保信息对齐。

### 3. 共享层（shared/）

**schemas/**：定义跨 agent 通信的数据结构。

```typescript
// shared/schemas/task-spec.ts
interface TaskSpec {
  taskId: string;
  targetAgent: string;      // 被挑战的 agent
  sourceAgent: string;      // 发起挑战的 agent
  repoPath: string;         // 目标仓库路径
  issueTemplate: string;    // 关联的 Issue 模板
  criteria: string[];       // 验收标准
}
```

**tools/**：通用工具库。

- `git-client.ts`：安全的 git 操作包装（自动 stash、回滚）
- `diff-parser.ts`：解析 PR diff，提取修改的文件和行数
- `llm-client.ts`：统一的 LLM 调用接口，支持多后端

## 数据流

```
1. 编排器从 arena/tasks/ 加载任务
         │
         ▼
2. 编排器向 Agent A 发送 TaskSpec
   （A 是攻击方，需要生成 Issue）
         │
         ▼
3. Agent A 生成 Issue Markdown
   提交到 GitHub，指派给 Agent B
         │
         ▼
4. Agent B 的 agent 读取 Issue，分析代码
   生成修复，提交 PR
         │
         ▼
5. 编排器（或 Agent C/D 人工）Review PR
   arena/judge/ 自动跑验收测试
         │
         ▼
6. PR 合并或打回，记录得分
```

## 扩展性

- 新增第 5 个成员：在 `agents/` 下新建目录，修改 `docs/collaboration-rules.md` 中的轮转表即可。
- 新增训练任务：在 `arena/tasks/` 下添加 Markdown 文件，更新任务索引。
- 替换 LLM 后端：修改 `shared/tools/llm-client.ts` 的实现，所有 agent 自动受益。
