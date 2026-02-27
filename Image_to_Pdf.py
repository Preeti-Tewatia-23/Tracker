from PIL import Image
import os
image_path = input("Enter full path of image file: ")
if os.path.exists(image_path):
    image = Image.open(image_path)

    if image.mode != "RGB":
        image = image.convert("RGB")

    pdf_path = os.path.splitext(image_path)[0] + ".pdf"
    image.save(pdf_path)
    print("PDF saved at: ", pdf_path)
else:
    print("File not Found!")        