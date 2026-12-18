import os
import re

folder_path = input("Enter the folder path to work on: ")
old_substring = input("Enter the substring you want to change: ")
new_substring = input("Enter the substring you want to change it to: ")

for filename in os.listdir(folder_path):
    if old_substring in filename:
        new_filename = re.sub(old_substring, new_substring, filename)
        os.rename(os.path.join(folder_path, filename), os.path.join(folder_path, new_filename))
print ("done")
