# 迁移指南

如何把你们各自现有的 SWE agent 仓库迁移进这个协作仓库？

## 方案对比

| 方案 | 优点 | 缺点 | 推荐度 |
|------|------|------|--------|
| **Git subtree** | 保留完整 git 历史；可双向同步 | 操作稍复杂；合并冲突需手动处理 | ⭐⭐⭐⭐⭐ |
| **直接复制** | 最简单；无历史包袱 | 丢失 commit 历史；无法追溯变更 | ⭐⭐⭐ |
| **Git submodule** | 各 agent 独立仓库；版本可控 | 协作麻烦；每次跨仓库改代码很痛苦 | ⭐⭐ |

**推荐：Git subtree**。训练过程中你们会频繁地在本地同时调试多个 agent，subtree 让这一切都在一个仓库里完成。

## 方案一：Git subtree（推荐）

### 前提

确保你有每个 agent 的远程仓库地址，例如：
- A: `https://github.com/alice/swe-agent.git`
- B: `https://github.com/bob/swe-bot.git`
- C: `https://github.com/carol/code-monkey.git`
- D: `https://github.com/dave/bug-hunter.git`

### 步骤

以成员 A 为例：

```bash
# 1. 进入本仓库
cd Our-swe-agent

# 2. 将 A 的远程仓库添加为 remote（不拉取代码，只建立引用）
git remote add alice-agent https://github.com/alice/swe-agent.git

# 3. 用 subtree 把 A 的代码合并到 agents/agent-a/
#    --prefix 指定目标目录，--squash 可选（把对方历史压成一次提交）
git subtree add --prefix=agents/agent-a alice-agent main --squash

# 4. 完成。agents/agent-a/ 现在包含 A 的完整代码。
```

### 后续同步（从原仓库拉取更新）

如果 A 在自己的原仓库继续开发，想把这些更新同步到协作仓库：

```bash
git subtree pull --prefix=agents/agent-a alice-agent main --squash
```

### 反向推送（把在协作仓库的修改推回原仓库）

如果 A 直接在 `agents/agent-a/` 里改了代码，想把这些修改推回自己的原仓库：

```bash
git subtree push --prefix=agents/agent-a alice-agent main
```

> ⚠️ 反向推送可能产生冲突，建议尽量在一个地方（协作仓库或原仓库）做开发，不要两边同时改。

## 方案二：直接复制（最快上手）

如果你不在乎历史，只想快速把代码搬进来：

```bash
# 成员 A
cd /tmp
git clone https://github.com/alice/swe-agent.git
rm -rf swe-agent/.git
cp -r swe-agent/* Our-swe-agent/agents/agent-a/
cd Our-swe-agent
git add agents/agent-a/
git commit -m "migrate: 导入 agent-a 的初始代码"
```

## 方案三：Git submodule

```bash
# 初始化 submodule
git submodule add https://github.com/alice/swe-agent.git agents/agent-a

# 提交 .gitmodules
git add .gitmodules agents/agent-a
git commit -m "migrate: 添加 agent-a 为 submodule"
```

后续拉取更新：
```bash
git submodule update --remote --merge
```

> 不推荐。因为训练时你们会频繁修改 `agents/agent-a/` 里的代码，submodule 的工作流会让你怀疑人生。

## 迁移后检查清单

每个成员在迁移完成后，请在 `agents/agent-x/README.md` 中补充以下信息：

- [ ] 启动方式（如何运行这个 agent）
- [ ] 依赖安装命令
- [ ] 环境变量清单（API key、模型名称等）
- [ ] CLI 接口说明（它接收什么参数，输出什么格式）
- [ ] 已知的限制或假设

## 共享层接入

迁移完成后，建议把你们 agent 中通用的部分逐步迁移到 `shared/`：

1. **LLM 调用逻辑** → `shared/tools/llm-client.ts`
2. **Git 操作封装** → `shared/tools/git-client.ts`
3. **数据模型** → `shared/schemas/`

这不是强制的，但这样你们可以共享优化成果（比如换更快的模型、加更好的 retry 逻辑），而不是各自重复造轮子。

## 下一步

迁移完成后，阅读 `docs/collaboration-rules.md`，确定你们的代号、GitHub handle，然后开始 **第一轮训练**。
