# arena/judge/

自动化评审逻辑。

## 职责

接收一个 PR diff，根据对应任务的验收标准，输出评分报告。

## 输入

- PR diff（Unified diff 格式）
- 任务 ID（用于加载 `arena/tasks/<id>.md` 中的验收标准）

## 输出

JSON 格式的评分报告：

```json
{
  "taskId": "T001",
  "prNumber": 42,
  "overallScore": 4,
  "maxScore": 5,
  "criteria": [
    { "item": "空数组输入不再崩溃", "passed": true, "score": 1 },
    { "item": "单元测试覆盖该场景", "passed": true, "score": 1 },
    { "item": "代码 diff 不超过 5 行", "passed": false, "score": 0, "reason": "实际修改 12 行" }
  ],
  "summary": "修复方向正确，但引入了一些不必要的格式化改动。"
}
```

## 实现策略

当前阶段以 **半自动化** 为主：

1. **可自动化项**：代码行数统计、单元测试是否通过、语法错误检查
2. **需人工项**：修复方案是否优雅、是否引入副作用

未来可以逐步引入 LLM-as-Judge 对修复方案进行语义评估。
