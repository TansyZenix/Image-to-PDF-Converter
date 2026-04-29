import os
from PIL import Image, ImageOps


def fix_image_rotation(image):
    """修复图片的EXIF旋转问题，保持原始方向"""
    # 自动根据EXIF信息纠正图片方向（关键代码）
    return ImageOps.exif_transpose(image)


def convert_image_to_pdf(image_path, output_path=None):
    """将单个图片转换为PDF"""
    try:
        # 打开图片文件
        img = Image.open(image_path)

        # 修复图片旋转（核心修复）
        img = fix_image_rotation(img)

        # 确保图片是RGB模式（PDF只支持RGB）
        if img.mode == 'RGBA':
            img = img.convert('RGB')

        # 如果没有指定输出路径，使用图片文件名但更改扩展名
        if output_path is None:
            output_path = os.path.splitext(image_path)[0] + '.pdf'

        # 保存为PDF
        img.save(output_path, 'PDF')
        print(f"成功将 {image_path} 转换为 {output_path}")
        return output_path
    except Exception as e:
        print(f"转换 {image_path} 时出错: {e}")
        return None


def convert_images_to_pdf(image_paths, output_path):
    """将多个图片合并转换为一个PDF"""
    try:
        images = []
        first_image = None

        # 处理所有图片
        for img_path in image_paths:
            img = Image.open(img_path)
            # 修复图片旋转（核心修复）
            img = fix_image_rotation(img)

            if img.mode == 'RGBA':
                img = img.convert('RGB')

            if first_image is None:
                first_image = img
            else:
                images.append(img)

        # 保存为PDF
        if first_image:
            first_image.save(output_path, save_all=True, append_images=images)
            print(f"成功将 {len(image_paths)} 张图片合并转换为 {output_path}")
            return output_path
        else:
            print("没有有效的图片可转换")
            return None
    except Exception as e:
        print(f"转换图片到PDF时出错: {e}")
        return None


def main():
    # 直接在代码中指定图片路径和输出PDF路径
    image_paths = [
        "image.jpg"
    ]
    output_pdf = "output.pdf"
    convert_images_to_pdf(image_paths, output_pdf)


if __name__ == "__main__":
    main()