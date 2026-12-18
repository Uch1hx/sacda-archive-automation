import os
import subprocess

# Set path to directory containing PDF files to compress
pdf_directory = input("Path:")

# Set maximum file size in megabytes
max_size = 1.5

# Loop through all files in directory
for filename in os.listdir(pdf_directory):
    if filename.lower().endswith('.pdf'):
        filepath = os.path.join(pdf_directory, filename)
        # Get current file size in bytes
        size_in_bytes = os.path.getsize(filepath)

        # Convert to megabytes
        size_in_mb = size_in_bytes / (1024 * 1024)

        # Check if file size is already below max_size
        if size_in_mb < max_size:
            print(f"{filename} is already below {max_size} MB")
            continue

        print(f"Compressing {filename}...")

        # Set arguments for Ghostscript
        gs_args = [
            'gswin64c.exe', # Path to Ghostscript executable
            '-sDEVICE=pdfwrite',
            '-dCompatibilityLevel=1.4',
            '-dPDFSETTINGS=/screen',
            '-dNOPAUSE',
            '-dBATCH',
            '-dQUIET',
            '-dEmbedAllFonts=true',
            f'-dMaxSubsetPct=100',
            f'-dPDFSETTINGS=/screen',
            f'-dSubsetFonts=true',
            f'-dCompressFonts=true',
            f'-dDetectDuplicateImages=true',
            f'-dDownsampleColorImages=true',
            f'-dColorImageDownsampleType=/Average',
            f'-dColorImageResolution=72',
            f'-dGrayImageDownsampleType=/Average',
            f'-dGrayImageResolution=72',
            f'-dMonoImageDownsampleType=/Average',
            f'-dMonoImageResolution=72',
            f'-sOutputFile=-',
            f'{filepath}'
        ]

        # Run Ghostscript with arguments
        p = subprocess.Popen(gs_args, stdout=subprocess.PIPE)

        # Save compressed PDF to new file
        compressed_filename = f"compressed_{filename}"
        with open(os.path.join(pdf_directory, compressed_filename), 'wb') as compressed_pdf_file:
            compressed_pdf_file.write(p.communicate()[0])

        # Delete original file
        os.remove(filepath)

        # Rename compressed file to original filename
        os.rename(
            os.path.join(pdf_directory, compressed_filename),
            os.path.join(pdf_directory, filename)
        )

        print(f"Finished compressing {filename}")

print("Done")
