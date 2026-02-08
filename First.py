import os

# Change this path to your directory
directory_path = "/SAP_GRC_BY_Farheen"

# List all files and folders
items = os.listdir(directory_path)

print("Files and Folders in Directory:")
for item in items:
    print(item)
