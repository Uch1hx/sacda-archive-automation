import os
import fitz

# Ask user for path to TIFF files
path = input("Enter path to TIFF files: ")

# Get list of TIFF files in path
tif_files = [f for f in os.listdir(path) if f.endswith('.tif')]

# Loop through each TIFF file and convert to PDF
for tif_file in tif_files:
    tif_path = os.path.join(path, tif_file)
    pdf_path = os.path.join(path, tif_file[:-4] + '.pdf')
    with fitz.open(tif_path) as doc:
        doc.save(pdf_path)
        print(f"Converted {tif_file} to {pdf_path}")
