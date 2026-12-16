# Agentic Web Game

一个面向自动化软件交付的 Python Web App 基础项目。首版包含 FastAPI 页面、状态 API、pytest 测试和 GitHub Actions CI。

## 本地运行

```shell
python -m venv .venv
.venv/Scripts/activate
pip install -e ".[dev]"
uvicorn app.main:app --reload
```

打开 `http://127.0.0.1:8000`。

## 棋验

```shell
pytest
ruff check .
ruff format --check .
```

## Azure 部署约定

- 分支保护阻止直接提交受保护分支。
- CI 使用 GitHub Actions 和固定版本依赖。
- Azure 部署使用 GitHub OIDC，不提交长期凭据。
- 首版合并前要求人工审批；生产部署前同样要求人工审批。
