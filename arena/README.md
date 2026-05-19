# arena/

训练场核心目录。定义任务、管理模板、执行自动化评审。

## 子目录说明

- `tasks/`：训练任务库。每个任务是一份 Markdown，描述一个具体的 bug 场景。
- `templates/`：Issue 和 PR 的标准模板，确保格式统一。
- `judge/`：自动化评审逻辑。接收 PR diff，根据验收标准打分。

## 任务生命周期

```
1. 创建任务 → arena/tasks/T###.md
2. 编排器派发 → 指定给攻击方 agent
3. 攻击方生成 Issue → 使用 arena/templates/issue.md
4. 防守方修复 → 提交 PR
5. 评审 → arena/judge/ 自动测试 + 人工 Review
6. 记录得分 → arena/scoreboard.md
```

## 添加新任务

1. 在 `tasks/` 下新建 `T###.md`，编号递增。
2. 遵循任务模板格式（见 `tasks/TEMPLATE.md`）。
3. 在 `tasks/index.md` 中登记任务。
