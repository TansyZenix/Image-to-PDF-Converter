import os
from PIL import Image, ImageOps

# A4 尺寸对应像素：在 300 DPI 下（宽 × 高）
A4_WIDTH, A4_HEIGHT = 2480, 3508
DPI = 300  # 设置高分辨率输出

def convert_image_to_pdf(image_path, output_path=None):
    """将单个图片转换为PDF，适配A4大小并提高分辨率"""
    try:
        img = Image.open(image_path)
        if img.mode == 'RGBA':
            img = img.convert('RGB')

        # 创建白色A4画布
        a4_canvas = Image.new('RGB', (A4_WIDTH, A4_HEIGHT), 'white')
        img = ImageOps.contain(img, (A4_WIDTH, A4_HEIGHT))  # 等比缩放
        paste_x = (A4_WIDTH - img.width) // 2
        paste_y = (A4_HEIGHT - img.height) // 2
        a4_canvas.paste(img, (paste_x, paste_y))

        if output_path is None:
            output_path = os.path.splitext(image_path)[0] + '.pdf'

        # 保存 PDF 并设置 DPI
        a4_canvas.save(output_path, 'PDF', resolution=DPI)
        print(f"成功将 {image_path} 转换为 {output_path}")
        return output_path
    except Exception as e:
        print(f"转换 {image_path} 时出错: {e}")
        return None


def convert_images_to_pdf(image_paths, output_path):
    """将多个图片合并为高分辨率 A4 PDF"""
    try:
        images = []
        for img_path in image_paths:
            img = Image.open(img_path)
            if img.mode == 'RGBA':
                img = img.convert('RGB')

            a4_canvas = Image.new('RGB', (A4_WIDTH, A4_HEIGHT), 'white')
            img = ImageOps.contain(img, (A4_WIDTH, A4_HEIGHT))
            paste_x = (A4_WIDTH - img.width) // 2
            paste_y = (A4_HEIGHT - img.height) // 2
            a4_canvas.paste(img, (paste_x, paste_y))
            images.append(a4_canvas)

        if images:
            first_image = images[0]
            rest_images = images[1:]
            first_image.save(output_path, save_all=True, append_images=rest_images, resolution=DPI)
            print(f"成功将 {len(image_paths)} 张图片合并转换为 {output_path}")
            return output_path
        else:
            print("没有有效的图片可转换")
            return None
    except Exception as e:
        print(f"转换图片到PDF时出错: {e}")
        return None


def main():
    image_paths = [
        "image1.jpg",
        "image2.jpg",
        "image3.jpg",
    ]
    output_pdf = "./output.pdf"
    # output_pdf = "./output/merged.pdf"
    convert_images_to_pdf(image_paths, output_pdf)


if __name__ == "__main__":
    main()
