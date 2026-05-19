# Our SWE-Agent

> 4人协作的 SWE agent 训练仓库。

## 协作规则

4 人代号：A (`agent-a/`)、B (`agent-b/`)、C (`agent-c/`)、D (`agent-d/`)。

训练方式：**顺时针提 Issue，逆时针修复**。

```
A -> B -> C -> D -> A
```

| 轮次 | 攻击方（提 Issue） | 防守方（提 PR） | Reviewer |
|------|------------------|----------------|----------|
| 1    | A → B            | B              | C        |
| 2    | B → C            | C              | D        |
| 3    | C → D            | D              | A        |
| 4    | D → A            | A              | B        |

- 创建 Issue 选择 **"挑战 Issue"** 模板。
- PR 描述会自动填充模板，请按模板填写并关联 Issue。
- PR 必须至少 1 人 Review 后才能合并。

## 迁移指南

新成员参考 `docs/onboarding-guide.md`，把自己的 agent 仓库通过 git subtree 合并进来。
