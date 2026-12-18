from PIL import Image
import os
import PyPDF2
import shutil
def reduce_image_size(filepath, max_size=1000000):
    # check if the file is an image
    if not filepath.endswith((".jpg", ".jpeg", ".png")):
        raise ValueError("File must be a JPEG or PNG image.")
    
    # open the image
    img = Image.open(filepath)
    
    # get the current file size
    current_size = img.size
    
    # if the current file size is already under 1 MB, skip this file
    if current_size <= max_size:
        img.close()
        return
    
    # get the current quality value or set a default value of 80
    quality = img.info.get('quality', 90)
    
    # reduce the quality of the image until it is under 1 MB
    while current_size > max_size:
        img.save(filepath, optimize=True, quality=quality-10)
        print("Processing...",filepath)
        current_size = os.path.getsize(filepath)
        quality -= 10
    
    # close the image
    img.close()

source_dir = input("Enter Masters Path: ")
destination_dir = input("Enter Access Path: ")
files = os.listdir(source_dir)

# loop through each file in the list and copy it to the destination directory
for file in files:
    source_path = os.path.join(source_dir, file)
    destination_path = os.path.join(destination_dir, file)
    shutil.copy(source_path, destination_path)

accessfile = os.listdir(destination_dir)
for file in accessfile:
    filepath = os.path.join(destination_dir, file)
    if filepath.endswith(".jpg") or filepath.endswith(".jpeg") or filepath.endswith(".png"):
        reduce_image_size(filepath)
    if filepath.endswith(".pdf"):
        pdfreader = PdfileReader(file)
        num_pages = pdfreader.numPages
        print(num_pages)
