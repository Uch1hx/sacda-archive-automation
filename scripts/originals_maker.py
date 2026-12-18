import os
import pandas as pd

def rename_files(path_to_work_on, path_to_excel_file):
    # go through all the subdirectories and find all directories with the name originals
    for root, dirs, files in os.walk(path_to_work_on):
        # go through all subdirectories inside the originals folder
        for dir in dirs:
            if dir == 'originals': 
                for root2, dirs2, files2 in os.walk(os.path.join(root, dir)):  
                    # move all the files inside the originals folder
                    for file in files2:
                        # read excel file
                        df = pd.read_excel(path_to_excel_file)
                        # search for each file name in the folder against the list of names in the localIdentifier column of the excel
                        for index, row in df.iterrows():
                            if str(row['localIdentifier']) in file:
                                # rename the file to the accessIdentifier column in the excel for the same index of the localIdentifier column the name is saved in
                                new_filename = row['accessIdentifier'] + os.path.splitext(file)[1]
                                if os.path.exists(os.path.join(root2, new_filename)):
                                    print(f"File {new_filename} already exists in {root2}")
                                else:
                                    os.rename(os.path.join(root2, file), os.path.join(root2, new_filename))
                                    # print every change it makes
                                    print(f'Renamed {file} to {new_filename}')
                                    break
                            # if a name matches with or without the extension 
                            elif str(row['localIdentifier']) in os.path.splitext(file)[0]:
                                new_filename = row['accessIdentifier'] + os.path.splitext(file)[1]
                                if os.path.exists(os.path.join(root2, new_filename)):
                                    print(f"File {new_filename} already exists in {root2}")
                                else:
                                    os.rename(os.path.join(root2, file), os.path.join(root2, new_filename))
                                    # print every change it makes
                                    print(f'Renamed {file} to {new_filename}')
                                    break
                        else:
                            print(f"No match found for {file}")

if __name__ == '__main__':
    path_to_work_on = input(r'path/to/folder') # replace with the path of the folder you want to work on
    path_to_excel_file = r'G:\SACDA_Collections\SACDA 2022\2022_13 Canadian Sikh Heritage Interviews collection\xl.xlsx' # replace with the path of the excel file
    rename_files(path_to_work_on, path_to_excel_file)
