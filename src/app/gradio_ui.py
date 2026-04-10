from __future__ import annotations

import gradio as gr
import requests

from src.core.config import load_config


def create_ui(api_base: str) -> gr.Blocks:
    def _ask(question: str) -> tuple[str, str]:
        if not question.strip():
            return "请输入问题。", ""
        resp = requests.post(f"{api_base}/chat", json={"question": question}, timeout=120)
        if resp.status_code >= 300:
            return f"请求失败：{resp.status_code} {resp.text}", ""
        data = resp.json()
        answer = data.get("answer", "")
        refs = data.get("contexts", [])
        ref_text = "\n\n".join([f"- {r['source']}\n{r['text'][:200]}..." for r in refs])
        return answer, ref_text

    with gr.Blocks(title="AI教学RAG") as demo:
        gr.Markdown("# AI教学RAG Demo")
        question = gr.Textbox(label="提问", lines=4, placeholder="请输入你的问题")
        ask_btn = gr.Button("提交")
        answer = gr.Textbox(label="回答", lines=10)
        refs = gr.Textbox(label="参考片段", lines=12)
        ask_btn.click(fn=_ask, inputs=[question], outputs=[answer, refs])
    return demo


def launch_ui(
    host: str | None = None, api_port: int | None = None, ui_port: int | None = None
) -> None:
    cfg = load_config()
    run_host = host or cfg.server.get("host", "127.0.0.1")
    run_api_port = api_port or int(cfg.server.get("api_port", 8000))
    run_ui_port = ui_port or int(cfg.server.get("ui_port", 7860))
    api_base = f"http://{run_host}:{run_api_port}"
    demo = create_ui(api_base)
    demo.launch(server_name=run_host, server_port=run_ui_port)
