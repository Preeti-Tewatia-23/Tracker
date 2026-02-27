import os
import shutil

def organize_files(folder_path):
    file_types = {
        'Images':['.jpg','.jpeg', '.png','.gif'],
        'Documents': ['.pdf','.docx','.txt'],
        'Excel': ['.csv', '.xlsx'],
        'Videos': ['.mp4','.mkv'],
        'Programs': ['.py','.c','.cpp']
    }
    for filename in os.listdir(folder_path):
        file_path = os.path.join(folder_path, filename)

        if os.path.isfile(file_path):
            ext = os.path.splitext(filename)[1].lower()
            moved = False

            for folder_name, extensions in file_types.items():
                if ext in extensions:
                    target_folder = os.path.join(folder_path, folder_name)
                    os.makedirs(target_folder, exist_ok=True)
                    shutil.move(file_path, os.path.join(target_folder, filename))
                    moved = True
                    break

            if not moved:
                others_folder = os.path.join(folder_path, 'Others')
                os.makdirs(others_folder, exist_ok=True)
                shutil.move(file_path,os.path.join(others_folder, filename)) 

    print("Files Organized Successfully!")

if __name__=="__main__":
    path = input("Enter the folder path to organize: ")
    organize_files(path)                  


#   C:\Users\user\OneDrive\Desktop\Python
    