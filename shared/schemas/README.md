# shared/schemas/

跨 agent 通信的数据结构定义。

## 当前定义

### TaskSpec

描述一个训练任务的基本信息。

```typescript
interface TaskSpec {
  taskId: string;
  targetAgent: string;      // 被挑战的 agent 代号，如 "agent-b"
  sourceAgent: string;      // 发起挑战的 agent 代号，如 "agent-a"
  repoPath: string;         // 目标仓库在本地的绝对路径
  issueTemplate: string;    // 关联 Issue 模板的路径（相对 arena/templates/）
  criteria: string[];       // 验收标准文本列表
}
```

### AgentOutput

agent 执行后的标准输出结构。

```typescript
interface AgentOutput {
  taskId: string;
  analysis: string;         // 分析过程（Markdown）
  diff: string;             // Unified diff 格式的代码修改
  prTitle: string;
  prBody: string;
  confidence: number;       // 0-1，agent 对修复的自信程度
}
```

## 版本管理

契约变更需要全组成员同意，并在 `CHANGELOG.md` 中记录。
