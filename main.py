from __future__ import annotations

import argparse

import uvicorn

from src.app.gradio_ui import launch_ui
from src.core.config import load_config
from src.rag.ingest import ingest_corpus


def cmd_ingest() -> None:
    cfg = load_config()
    result = ingest_corpus(cfg)
    print(result)


def cmd_serve(host: str | None, port: int | None) -> None:
    cfg = load_config()
    run_host = host or cfg.server.get("host", "127.0.0.1")
    run_port = port or int(cfg.server.get("api_port", 8000))
    uvicorn.run("src.app.main:app", host=run_host, port=run_port, reload=False)


def cmd_ui(host: str | None, port: int | None, api_port: int | None) -> None:
    cfg = load_config()
    run_host = host or cfg.server.get("host", "127.0.0.1")
    run_ui_port = port or int(cfg.server.get("ui_port", 7860))
    run_api_port = api_port or int(cfg.server.get("api_port", 8000))
    launch_ui(host=run_host, api_port=run_api_port, ui_port=run_ui_port)


def main() -> None:
    parser = argparse.ArgumentParser(description="AI教学 RAG Root CLI")
    sub = parser.add_subparsers(dest="cmd", required=True)

    sub.add_parser("ingest", help="构建语料索引")

    serve_p = sub.add_parser("serve", help="启动 FastAPI")
    serve_p.add_argument("--host", default=None)
    serve_p.add_argument("--port", type=int, default=None)

    ui_p = sub.add_parser("ui", help="启动 Gradio 页面")
    ui_p.add_argument("--host", default=None)
    ui_p.add_argument("--port", type=int, default=None, help="Gradio 页面端口")
    ui_p.add_argument("--api-port", type=int, default=None, help="后端 API 端口")

    args = parser.parse_args()
    if args.cmd == "ingest":
        cmd_ingest()
    elif args.cmd == "serve":
        cmd_serve(args.host, args.port)
    elif args.cmd == "ui":
        cmd_ui(args.host, args.port, args.api_port)


if __name__ == "__main__":
    main()
