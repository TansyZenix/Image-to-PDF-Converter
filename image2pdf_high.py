import cv2
import numpy as np
from PIL import Image
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
import os


def enhance_image(image_path):
    """对图像进行清晰化处理"""
    # 读取图像
    img = cv2.imread(image_path)
    if img is None:
        raise ValueError(f"无法读取图像: {image_path}")

    # 转换为灰度图
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # 使用非局部均值去噪
    denoised = cv2.fastNlMeansDenoising(gray, None, 10, 7, 21)

    # 使用拉普拉斯算子增强边缘
    laplacian = cv2.Laplacian(denoised, cv2.CV_64F)
    sharpened = denoised + 0.7 * laplacian

    # 归一化处理
    sharpened = np.uint8(cv2.normalize(sharpened, None, 0, 255, cv2.NORM_MINMAX))

    # 转换回BGR格式以便保存
    enhanced_img = cv2.cvtColor(sharpened, cv2.COLOR_GRAY2BGR)

    return enhanced_img


def image_to_pdf(image_path, pdf_path, enhance=True):
    """将图像转换为PDF，可选择是否先进行清晰化处理"""
    try:
        # 如果需要，先增强图像
        if enhance:
            enhanced_img = enhance_image(image_path)
            # 保存增强后的图像为临时文件
            temp_path = "temp_enhanced_image.jpg"
            cv2.imwrite(temp_path, enhanced_img)
            img = Image.open(temp_path)
        else:
            img = Image.open(image_path)

        # 创建PDF
        c = canvas.Canvas(pdf_path, pagesize=letter)
        width, height = letter

        # 调整图像大小以适应PDF页面
        img_width, img_height = img.size
        ratio = min(width / img_width, height / img_height)
        new_width = img_width * ratio
        new_height = img_height * ratio

        # 将图像绘制到PDF上
        c.drawImage(image_path if not enhance else temp_path,
                    (width - new_width) / 2,
                    (height - new_height) / 2,
                    width=new_width,
                    height=new_height)

        # 保存PDF
        c.save()
        print(f"PDF已保存至: {pdf_path}")

        # 清理临时文件
        if enhance and os.path.exists(temp_path):
            os.remove(temp_path)

    except Exception as e:
        print(f"处理过程中出错: {str(e)}")


if __name__ == "__main__":
    # 示例用法
    input_image = "./image.jpg"
    output_pdf = "./output.pdf"  # 输出PDF路径

    # 处理图像并转换为PDF
    image_to_pdf(input_image, output_pdf, enhance=True)
