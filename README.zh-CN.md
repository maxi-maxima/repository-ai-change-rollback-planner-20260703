# repository-ai-change-rollback-planner-20260703

Convert an AI code-change diff into a rollback plan with risk-ranked files and commands.

## 解决的痛点
AI Agent 和高速迭代的开发流程会产生很多难以审计的记录、配置和媒体资产。本项目把其中一个高频问题做成可本地运行、可进 CI 的小工具。

## 为什么现在值得做
近期趋势集中在 AI 编程智能体、MCP、CLI 工作流、成本控制、安全和内容溯源。团队需要不依赖云端、能快速给出证据的开源工具。

## 安装/运行
只需要 Python 3.9+，无第三方依赖。

```bash
python repository_ai_change_rollback_planner.py --help
python repository_ai_change_rollback_planner.py examples/change.diff --repo-name demo-app
```

## 示例
示例输入在 `examples/change.diff`。

```bash
python repository_ai_change_rollback_planner.py examples/change.diff --repo-name demo-app
```

## 路线图
- 增加 GitHub Action 示例。
- 增加更丰富的机器可读输出。
- 根据社区反馈补充真实场景 fixtures。

## License
MIT
