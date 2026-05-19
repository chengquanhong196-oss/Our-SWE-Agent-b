# 新成员 onboarding 指南

> 如何把你自己原有的 SWE agent 仓库，合并进 `Our-swe-agent` 协作仓库。

## 前置条件

- 本地已安装 Git
- 你有自己 SWE agent 仓库的 GitHub 地址
- 你有本协作仓库的写权限（已添加为协作者）

## 快速操作（5 步）

### 第 1 步：克隆协作仓库

```bash
git clone https://github.com/Archephron/Our-swe-agent.git
cd Our-swe-agent
```

### 第 2 步：添加你自己的远程

假设你是成员 B，你的仓库地址是 `https://github.com/<your-name>/your-swe-agent.git`：

```bash
git remote add agent-b https://github.com/<your-name>/your-swe-agent.git
```

> 把 `agent-b` 换成你自己的代号（agent-a / agent-b / agent-c / agent-d），把 URL 换成你的真实仓库地址。

### 第 3 步：确认你的分支名

```bash
git fetch agent-b
git branch -r | grep agent-b
```

你会看到类似：
```
  agent-b/main
  agent-b/feature/sprint1-foundation
```

**记下你要合并的分支名**。下面示例用 `main`，如果你的分支名不同，请替换。

### 第 4 步：移除占位文件并合并

```bash
# 删除占位 README（避免与你自己仓库的 README 冲突）
git rm agents/agent-b/README.md

# 提交删除
git commit -m "chore: remove placeholder README before subtree merge"

# 用 subtree 把代码合并进来
git subtree add --prefix=agents/agent-b agent-b main --squash
```

> ⚠️ 如果你的分支不是 `main`，把上面命令里的 `main` 换成实际分支名，比如 `feature/sprint1-foundation`。

### 第 5 步：验证并推送

```bash
# 查看合并结果
ls agents/agent-b/

# 确认没问题后推送到协作仓库
git push origin master
```

## 常见问题

### Q1: `git subtree add` 报错 "prefix already exists"

说明你忘了删占位文件。先执行：

```bash
git rm -r agents/agent-b/
git commit -m "chore: remove placeholder before subtree merge"
```

然后重新执行 `git subtree add`。

### Q2: 我想保留自己仓库的完整 git 历史

去掉 `--squash` 参数：

```bash
git subtree add --prefix=agents/agent-b agent-b main
```

这样对方仓库的每一次 commit 都会保留。缺点是会让协作仓库的 log 变得很乱。

### Q3: 合并后如何拉取原仓库的更新

```bash
git subtree pull --prefix=agents/agent-b agent-b main --squash
```

### Q4: 我想把在协作仓库里的修改推回自己的原仓库

```bash
git subtree push --prefix=agents/agent-b agent-b main
```

> ⚠️ 强烈建议：**不要两边同时改**。要么在自己的原仓库开发然后 `pull` 进来，要么只在协作仓库里改然后 `push` 回去。两边同时改会导致冲突。

### Q5: 我的仓库有子模块（submodule），会出问题吗

subtree 对 submodule 的处理是原样保留。但如果 submodule 的路径是相对路径，合并后可能需要调整。遇到问题时先在本地验证：

```bash
cd agents/agent-b
git submodule update --init --recursive
```

## 完成检查清单

迁移完成后，请在 `agents/agent-<x>/README.md` 中确认以下信息存在：

- [ ] 项目简介与技术栈
- [ ] 安装依赖的步骤
- [ ] 启动 agent 的命令
- [ ] CLI 参数说明（接收什么、输出什么）
- [ ] 环境变量清单（API key、模型名称等）
- [ ] 已知限制

## 下一步

4 个人都迁移完成后，阅读 `docs/collaboration-rules.md`，确定 GitHub handle 和第一轮训练任务。
