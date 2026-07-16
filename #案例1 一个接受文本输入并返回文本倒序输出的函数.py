#案例1 一个接受文本输入并返回文本倒序输出的函数
import gradio as gr

def reverse_text(text):
    return text[::-1]

demo = gr.Interface(
    fn=reverse_text,
    inputs="text",
    outputs="text"
)

demo.launch(server_port=7860)