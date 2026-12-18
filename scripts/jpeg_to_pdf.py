import os
from PIL import Image
from datetime import datetime

# Get the source folder path from the user
src_folder = input("Enter the path of the source folder: ")

# Get the destination folder path from the user
dst_folder = input("Enter the path of the destination folder: ")

# Loop through all the files in the source directory
for filename in os.listdir(src_folder):
    # Check if the file is a JPEG
    if filename.endswith(".JPG") or filename.endswith(".jpeg"):
        # Split the filename into its base and extension
        base, ext = os.path.splitext(filename)
        # Split the base into its parts
        parts = base.split("_")
        # If the base has only one part, it's a standalone JPEG
        if len(parts) == 1:
            # Convert the JPEG to a PDF
            img_path = os.path.join(src_folder, filename)
            img = Image.open(img_path)
            pdf_path = os.path.join(dst_folder, base + ".pdf")
            img.save(pdf_path, "PDF", resolution=100.0)
            # Delete the original JPEG
            os.remove(img_path)
        # If the base has two or more parts, it's a multi-page PDF
        else:
            # Create a new PDF file
            pdf_path = os.path.join(dst_folder, base + ".pdf")
            # Loop through all the parts of the base name
            for i in range(len(parts)):
                # Create the filename of the JPEG
                img_name = base + "_" + str(i+1).zfill(4) + ext
                img_path = os.path.join(src_folder, img_name)
                # Open the JPEG and add it to the PDF file
                if os.path.exists(img_path):
                    img = Image.open(img_path)
                    img.save(pdf_path, "PDF", resolution=100.0, append=True)
                    # Delete the original JPEG
                    os.remove(img_path)
