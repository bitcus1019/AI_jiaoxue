# AI_jiaoxue RAG Demo

一个面向教学场景的模块化 Python RAG 项目：
- 语料目录固定在 `Corpus/`（当前支持 `.md`）
- 检索层使用本地 `ChromaDB`
- 生成模型通过火山引擎 API 调用
- 提供 CLI、FastAPI 与 Gradio 页面

## 1. 安装

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

## 2. 配置

编辑 `config.yaml`：
- `volcengine.api_key`、`volcengine.model` 必填（用于生成）
- 若把 `embedding.provider` 设为 `volcengine`，则 `volcengine.embedding_model` 也必填

## 3. 构建索引

```bash
python main.py ingest
```

## 4. 启动后端 API（CLI 启动）

```bash
python main.py serve
```

接口：
- `GET /health`
- `POST /ingest`
- `POST /chat`

## 5. 启动 Gradio 网页

```bash
python main.py ui
```

默认地址：`http://127.0.0.1:7860`

## 6. 预留扩展

`src/data/loaders/registry.py` 已为后续 `docx/pdf` 加载器预留注册入口。
