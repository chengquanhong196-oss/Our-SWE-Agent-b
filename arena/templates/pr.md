# PR 模板

## 标题格式

```
[<target>-fix-<task-id>] <简短修复描述>
```

## 正文模板

```markdown
## 关联 Issue

Closes #<issue-number>

## 修复思路

<agent 的分析摘要：问题根因是什么，为什么选择这个修复方案。>

## 改动内容

| 文件 | 改动说明 |
|------|----------|
| `<path>` | <说明> |

## 验证结果

- [ ] 本地测试通过
- [ ] 新增/更新单元测试
- [ ] 符合 `arena/tasks/<task-id>.md` 中的验收标准

## Agent 分析日志

<details>
<summary>点击查看完整分析过程</summary>

```
<agent 的推理日志或 analysis.md 内容>
```

</details>
```
