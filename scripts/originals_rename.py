import os
import pandas as pd

# Ask the user for the path to search for subdirectories
path = input("Enter path to search for subdirectories: ")

# Create a list of all subdirectories in the specified path
subdirs = [os.path.join(path, d) for d in os.listdir(path) if os.path.isdir(os.path.join(path, d))]

# Ask the user for the path to the Excel file containing the mapping between local and access identifiers
excel_file_path = input("Enter path to Excel file with identifier mapping: ")

# Load the Excel file into a pandas DataFrame
df = pd.read_excel(excel_file_path)

# Print the list of local and access identifiers
print(df[['localIdentifier', 'accessIdentifier']])

# Loop through each subdirectory
for subdir in subdirs:
    # Open the 'originals' subdirectory
    originals_dir = os.path.join(subdir, 'originals')
    if os.path.isdir(originals_dir):
        # Loop through each file in the 'originals' subdirectory
        for filename in os.listdir(originals_dir):
            # Check if the file name matches a local identifier in the Excel file
            local_identifier = os.path.splitext(filename)[0]
            access_identifier = df.loc[df['localIdentifier'] == local_identifier, 'accessIdentifier'].values
            if access_identifier:
                # If a match is found, rename the file with the corresponding access identifier
                access_identifier = access_identifier[0]
                file_path = os.path.join(originals_dir, filename)
                new_filename = f"{access_identifier}{os.path.splitext(filename)[1]}"
                new_file_path = os.path.join(originals_dir, new_filename)
                os.rename(file_path, new_file_path)
                print(f"Renamed {filename} to {new_filename}")
            else:
                # If no match is found, print a warning message
                print(f"Warning: No access identifier found for {filename}")
    else:
        # If 'originals' subdirectory does not exist, print a warning message
        print(f"Warning: {subdir} does not have an 'originals' subdirectory")
