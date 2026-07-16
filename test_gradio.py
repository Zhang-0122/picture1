import gradio as gr
import sys

print("✅ Gradio导入成功", flush=True)

def reverse_text(text):
    try:
        return text[::-1]
    except Exception as e:
        return f"错误: {str(e)}"

demo = gr.Interface(
    fn=reverse_text,
    inputs="text",
    outputs="text",
    title="文本倒序工具",
    description="输入文本，点击提交即可看到倒序结果"
)

print("🚀 启动Gradio服务...", flush=True)
print("📡 访问地址: http://localhost:7863", flush=True)

demo.launch(
    share=False,
    server_name="127.0.0.1",
    server_port=7863,
    quiet=False,
    show_error=True,
    ssl_verify=False
)