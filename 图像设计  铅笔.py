#案例2 使用image组件输入图像，并将其转换为铅笔素描
import gradio as gr
import numpy as np# 导入NumPy库，用于图像处理
import matplotlib.pyplot as plt# 导入Matplotlib库，用于图像显示
import cv2# 导入OpenCV库，用于图像处理
import os# 导入操作系统库，用于文件路径操作
def image_to_sketch(image):# 定义一个函数，用于将图像转换为铅笔素描
    gray_image=image.convert("L")# 将图像转换为灰度图像
    inverted_image=255-np.array(gray_image)# 将灰度图像转换为NumPy数组，取反，得到反相图像
    blurred=cv2.GaussianBlur(inverted_image,(21,21),0)# 对反相图像进行高斯模糊处理，得到模糊图像
    inverted_blurred=255-blurred# 对模糊图像取反，得到反相模糊图像
    pencil_sketch=cv2.divide(np.array(gray_image),inverted_blurred,scale=256.0)# 计算铅笔素描图像，将灰度图像除以反相模糊图像，得到铅笔素描图像
    pencil_sketch=255-pencil_sketch# 将铅笔素描图像取反，得到铅笔素描图像
    return pencil_sketch# 返回铅笔素描图像


#界面配置
demo=gr.Interface(fn=image_to_sketch,# 定义一个界面，将image_to_sketch函数作为输入函数
    inputs=[gr.Image(label="上传图片",type="pil")],# 输入为图像
    outputs=[gr.Image(label="铅笔素描",type="pil")],# 输出为图像
    title="图像转铅笔画",
    description="将上传的图像转换为铅笔素描"
)
demo.launch(server_port=7864)# 启动界面 

