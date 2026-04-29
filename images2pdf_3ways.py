import os
from PIL import Image, ImageOps

# A4尺寸：300 DPI 下的像素大小
A4_WIDTH, A4_HEIGHT = 2480, 3508
DPI = 300


def convert_image_to_pdf(image_path, output_path=None):
    """将单个图片转换为PDF，适配A4并提高分辨率"""
    try:
        img = Image.open(image_path)
        if img.mode == 'RGBA':
            img = img.convert('RGB')

        a4_canvas = Image.new('RGB', (A4_WIDTH, A4_HEIGHT), 'white')
        img = ImageOps.contain(img, (A4_WIDTH, A4_HEIGHT))
        paste_x = (A4_WIDTH - img.width) // 2
        paste_y = (A4_HEIGHT - img.height) // 2
        a4_canvas.paste(img, (paste_x, paste_y))

        if output_path is None:
            output_path = os.path.splitext(image_path)[0] + '.pdf'

        a4_canvas.save(output_path, 'PDF', resolution=DPI)
        print(f"成功将 {image_path} 转换为 {output_path}")
        return output_path
    except Exception as e:
        print(f"转换 {image_path} 时出错: {e}")
        return None


def convert_images_to_pdf(image_paths, output_path):
    """将多个图片合并为一个高分辨率 A4 PDF"""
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
            print(f"成功将 {len(image_paths)} 张图片合并为 {output_path}")
            return output_path
        else:
            print("没有有效图片可合并")
            return None
    except Exception as e:
        print(f"合并 PDF 出错: {e}")
        return None


def convert_folder_images_to_pdf(folder_path, output_path):
    """将文件夹内所有图片合并为PDF（自动过滤格式，按文件名排序）"""
    valid_exts = ('.jpg', '.jpeg', '.png')
    all_files = os.listdir(folder_path)
    image_files = [os.path.join(folder_path, f) for f in sorted(all_files)
                   if f.lower().endswith(valid_exts)]

    if not image_files:
        print("该文件夹中没有可用的图片文件。")
        return None

    return convert_images_to_pdf(image_files, output_path)


def main():
    # 示例：文件夹批量转换
    # folder_path = "./images"  # 替换为你的文件夹路径
    # output_pdf = "./output.pdf"
    # convert_folder_images_to_pdf(folder_path, output_pdf)

    image_path = "./image.jpg"
    output_pdf = "./output.pdf"
    convert_image_to_pdf(image_path, output_pdf)


if __name__ == "__main__":
    main()
