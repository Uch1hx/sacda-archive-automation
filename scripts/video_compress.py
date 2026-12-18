import os
import subprocess

# Set the input and output folders
input_folder = input("/path/to/input/folder")
output_folder = input("/path/to/output/folder")

# Loop through all files in the input folder
for file_name in os.listdir(input_folder):
    # Check if the file is a video file
    if file_name.endswith(".mp4") or file_name.endswith(".avi") or file_name.endswith(".mov"):
        # Set the input and output file paths
        input_path = os.path.join(input_folder, file_name)
        output_path = os.path.join(output_folder, file_name)
        
        # Set the ffmpeg command arguments
        ffmpeg_args = [
            "ffmpeg", 
            "-i", input_path, 
            "-c:v", "libx264", 
            "-preset", "ultrafast", 
            "-crf", "23", 
            "-c:a", "aac", 
            "-b:a", "128k", 
            output_path
        ]
        
        # Call the ffmpeg command
        subprocess.run(ffmpeg_args)
        print("Finished Processing :",file_name)
