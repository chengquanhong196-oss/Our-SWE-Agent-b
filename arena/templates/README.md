# arena/templates/

Issue 和 PR 的标准模板。

## 使用方式

- GitHub 的 Issue/PR 创建页面会自动引用 `.github/ISSUE_TEMPLATE/` 和 `.github/PULL_REQUEST_TEMPLATE/` 下的模板。
- 脚本派发任务时，会读取本目录下的 Markdown 作为模板，填充变量后生成最终内容。

## 文件说明

- `issue.md`：攻击方提 Issue 时使用
- `pr.md`：防守方提 PR 时使用
