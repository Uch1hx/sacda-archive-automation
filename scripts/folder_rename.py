import os
folder_path = input("Enter path: ")
for file_name in os.listdir(folder_path):
   num = file_name[0:3]
   num = num.replace(' ','')
   new_name = '2022_13_' + num
   os.rename(os.path.join(folder_path, file_name), os.path.join(folder_path, new_name))
   print(file_name,"changed to :",new_name)
