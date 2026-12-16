# Azure 基础设施

第一阶段将使用 GitHub OIDC 和 Azure App Service 部署。

需要在 GitHub Environment `staging` 和 `production` 中配置：

- `AZURE_CLIENT_ID`
- `AZURE_TENANT_ID`
- `AZURE_SUBSCRIPTION_ID`
- `AZURE_RESOURCE_GROUP`
- `AZURE_STAGING_WEBAPP`
- `AZURE_PRODUCTION_WEBAPP`
- `AZURE_STAGING_URL`
- `AZURE_PRODUCTION_URL`

每个 Environment 同时保存生产部署时所需审批人员。

首次部署必须创建：

- staging 和 production App Service
- staging 和 production Linux Web App
- GitHub OIDC federated credential
- Container Registry 或通过 GHCR 部署配置
