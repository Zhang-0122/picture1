import gradio as gr
import numpy as np
from PIL import Image, ImageEnhance

def melancholy_filter(image, intensity=50, brightness=70, contrast=110):
    """
    忧郁风格色调滤镜
    - 降低饱和度（褪色感）
    - 偏向冷色调（蓝青色调）
    - 降低亮度（暗调）
    - 增加对比度（压抑感）
    """
    if image is None:
        return None

    img = Image.fromarray(image).convert("RGB")

    # 1. 降低饱和度（褪色感）
    enhancer = ImageEnhance.Color(img)
    sat_factor = 1.0 - (intensity / 100.0) * 0.7  # 最多降低70%饱和度
    img = enhancer.enhance(max(sat_factor, 0.1))

    # 2. 添加冷色调（偏蓝青）
    arr = np.array(img).astype(np.float32)
    # 增加蓝色通道，减少红色通道
    blue_shift = intensity / 100.0 * 40
    red_shift = intensity / 100.0 * 25
    arr[:, :, 0] = np.clip(arr[:, :, 0] - red_shift, 0, 255)   # R 通道降低
    arr[:, :, 2] = np.clip(arr[:, :, 2] + blue_shift, 0, 255)  # B 通道增加

    img = Image.fromarray(arr.astype(np.uint8))

    # 3. 调整亮度（变暗）
    enhancer = ImageEnhance.Brightness(img)
    img = enhancer.enhance(brightness / 100.0)

    # 4. 调整对比度（增加压抑感）
    enhancer = ImageEnhance.Contrast(img)
    img = enhancer.enhance(contrast / 100.0)

    return np.array(img)

def warm_filter(image, intensity=50):
    """暖色调滤镜（对比用）"""
    if image is None:
        return None
    img = Image.fromarray(image).convert("RGB")
    arr = np.array(img).astype(np.float32)
    arr[:, :, 0] = np.clip(arr[:, :, 0] + intensity * 0.5, 0, 255)
    arr[:, :, 2] = np.clip(arr[:, :, 2] - intensity * 0.3, 0, 255)
    return Image.fromarray(arr.astype(np.uint8))

with gr.Blocks(title="图像色调调整工具") as demo:
    gr.Markdown("# 🎨 图像色调调整工具")
    gr.Markdown("上传图片，调整参数实现忧郁风格等不同色调效果")

    with gr.Row():
        with gr.Column():
            input_image = gr.Image(label="上传图片", sources=["upload", "webcam"])
            intensity = gr.Slider(0, 100, value=50, step=1, label="忧郁程度")
            brightness = gr.Slider(20, 120, value=70, step=1, label="亮度")
            contrast = gr.Slider(50, 200, value=110, step=1, label="对比度")
            btn = gr.Button("应用忧郁滤镜", variant="primary")

        with gr.Column():
            output_image = gr.Image(label="处理结果")

    btn.click(
        fn=melancholy_filter,
        inputs=[input_image, intensity, brightness, contrast],
        outputs=output_image
    )

    gr.Markdown("""
### 📖 参数说明
| 参数 | 作用 | 建议范围 |
|------|------|----------|
| 忧郁程度 | 控制冷色调和褪色强度 | 30-70 |
| 亮度 | 越低越暗沉 | 60-80 |
| 对比度 | 越高越压抑 | 100-130 |
""")

demo.launch(theme=gr.themes.Soft(), server_port=7861)