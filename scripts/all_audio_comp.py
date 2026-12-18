import os
import subprocess

def compress_audio_files_in_directory(dir_path):
    # Loop through all files in the directory
    for filename in os.listdir(dir_path):
        filepath = os.path.join(dir_path, filename)

        # Check if the file is an audio file
        if filepath.lower().endswith((".mp3", ".m4a", ".wav")):
            # Compress the audio file using ffmpeg
            compressed_filepath = os.path.splitext(filepath)[0] + "_compressed.mp3"
            subprocess.call(["ffmpeg", "-i", filepath, "-codec:a", "libmp3lame", "-qscale:a", "5", "-y", compressed_filepath])
            os.replace(compressed_filepath, filepath)

def compress_audio_files_in_access_subdirectories(path):
    # Loop through all subdirectories in the path
    for dirpath, dirnames, filenames in os.walk(path):
        # Check if the current subdirectory is named "access"
        if os.path.basename(dirpath).lower() == "access":
            # Compress all audio files in the "access" subdirectory
            compress_audio_files_in_directory(dirpath)

# Ask the user for the path to the parent directory
parent_dir_path = input("Enter the path to the parent directory: ")

# Compress all audio files in "access" subdirectories
compress_audio_files_in_access_subdirectories(parent_dir_path)
