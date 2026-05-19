# scripts/

自动化脚本目录。

## 计划中的脚本

| 脚本 | 功能 |
|------|------|
| `dispatch-task.js` | 从 `arena/tasks/` 加载任务，生成 TaskSpec，分发给指定 agent |
| `generate-issue.js` | 调用攻击方 agent，生成 Issue 内容并自动提交到 GitHub |
| `run-judge.js` | 对指定 PR 运行 `arena/judge/` 的评审逻辑 |
| `update-scoreboard.js` | 根据最新评审结果更新 `arena/scoreboard.md` |
| `batch-eval.js` | 批量运行多个任务，生成对比报告 |
