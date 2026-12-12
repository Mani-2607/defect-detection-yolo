import os
import glob
import random
import shutil
import xml.etree.ElementTree as ET

SOURCE = "NEU-DET"
OUT = "dataset"
CLASSES = ["crazing", "inclusion", "patches", "pitted_surface", "rolled-in_scale", "scratches"]

images = {}
for ext in ["jpg", "bmp", "png"]:
    for path in glob.glob(SOURCE + "/**/*." + ext, recursive=True):
        name = os.path.splitext(os.path.basename(path))[0]
        images[name] = path

xml_files = glob.glob(SOURCE + "/**/*.xml", recursive=True)
random.seed(42)
random.shuffle(xml_files)
split = int(len(xml_files) * 0.8)

count = 0
for i, xml_path in enumerate(xml_files):
    part = "train" if i < split else "val"
    os.makedirs(OUT + "/images/" + part, exist_ok=True)
    os.makedirs(OUT + "/labels/" + part, exist_ok=True)

    name = os.path.splitext(os.path.basename(xml_path))[0]
    if name not in images:
        continue

    root = ET.parse(xml_path).getroot()
    w = float(root.find("size/width").text)
    h = float(root.find("size/height").text)

    lines = []
    for obj in root.findall("object"):
        label = obj.find("name").text
        if label not in CLASSES:
            continue
        box = obj.find("bndbox")
        xmin = float(box.find("xmin").text)
        ymin = float(box.find("ymin").text)
        xmax = float(box.find("xmax").text)
        ymax = float(box.find("ymax").text)
        x_center = (xmin + xmax) / 2 / w
        y_center = (ymin + ymax) / 2 / h
        box_w = (xmax - xmin) / w
        box_h = (ymax - ymin) / h
        lines.append(f"{CLASSES.index(label)} {x_center:.6f} {y_center:.6f} {box_w:.6f} {box_h:.6f}")

    image_path = images[name]
    shutil.copy(image_path, OUT + "/images/" + part + "/" + os.path.basename(image_path))
    with open(OUT + "/labels/" + part + "/" + name + ".txt", "w") as f:
        f.write("\n".join(lines))
    count += 1

with open("data.yaml", "w") as f:
    f.write("path: " + os.path.abspath(OUT).replace("\\", "/") + "\n")
    f.write("train: images/train\n")
    f.write("val: images/val\n")
    f.write("names:\n")
    for i, c in enumerate(CLASSES):
        f.write(f"  {i}: {c}\n")

print("Done! Converted", count, "images")
