# Microsoft Foundry 接入设计

本目录用于保存 Foundry Agent 配置、提示词版本、评测器和轨迹映射。

第一阶段不直接在 Agent 中保存密钥。部署 Foundry 后，GitHub Actions 应通过受控凭据读取以下配置：

- 需求澄清 Agent
- 架构设计 Agent
- 任务拆分 Agent
- 编码 Agent
- 测试 Agent
- 安全审查 Agent
- PR Reviewer Agent
- 部署 Agent

所有 Agent 的工具权限应遵循最小权限；代码审查 Agent 与编码 Agent 使用独立上下文。
