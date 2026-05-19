# shared/tools/

通用工具库。各 agent 可以直接导入使用。

## 计划中的工具

- `git-client.ts`：安全的 git 操作包装
  - clone / checkout / diff / stash / restore
  - 自动处理冲突和回滚
- `diff-parser.ts`：解析 Unified diff
  - 提取修改的文件列表、行数统计
- `llm-client.ts`：统一的 LLM 调用接口
  - 支持 OpenAI、Anthropic、Azure、本地模型
  - 统一的 retry、timeout、日志封装
- `repo-indexer.ts`：仓库索引
  - 为 agent 构建代码摘要，便于快速理解项目结构
