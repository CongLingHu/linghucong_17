import os
import xml.etree.ElementTree as ET
import matplotlib.pyplot as plt


def parse_xml_for_sizes(xml_dir):
    widths = []
    heights = []

    for file in os.listdir(xml_dir):
        if not file.endswith(".xml"):
            continue
        tree = ET.parse(os.path.join(xml_dir, file))
        root = tree.getroot()

        # 读取图像尺寸
        size = root.find("size")
        img_width = int(size.find("width").text)
        img_height = int(size.find("height").text)

        # 遍历所有object
        for obj in root.findall("object"):
            bndbox = obj.find("bndbox")
            xmin = int(bndbox.find("xmin").text)
            ymin = int(bndbox.find("ymin").text)
            xmax = int(bndbox.find("xmax").text)
            ymax = int(bndbox.find("ymax").text)

            w = (xmax - xmin) / img_width
            h = (ymax - ymin) / img_height
            widths.append(w)
            heights.append(h)

    return widths, heights


def plot_object_distribution(widths, heights, save_path="object_distribution.png"):
    plt.figure(figsize=(8, 6))
    plt.hexbin(widths, heights, gridsize=60, cmap='hot', bins='log', mincnt=1)
    plt.scatter(widths, heights, s=5, c='black', alpha=0.4)

    plt.xlabel("Width", fontsize=12)
    plt.ylabel("Height", fontsize=12)
    plt.title("Object Distribution", fontsize=14)
    #plt.text(0.25, -0.05, fontsize=18, ha="center")  # 模拟你的示例
    plt.xlim(0, 0.6)
    plt.ylim(0, 0.65)
    plt.grid(False)
    plt.tight_layout()
    plt.savefig(save_path, dpi=300)
    plt.show()


# ==== 使用方法 ====
xml_folder = r"D:\ylz\ultralytics-yolo11-20250624\ultralytics-yolo11-main\dataset\8_classes\Annotation"  # 替换为你的XML目录
widths, heights = parse_xml_for_sizes(xml_folder)
plot_object_distribution(widths, heights)
