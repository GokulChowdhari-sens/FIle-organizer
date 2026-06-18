import os
import shutil

file_category={
    "Documents": [".pdf", ".docx", ".txt", ".xlsx", ".pptx", ".doc"],
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".tiff"],
    "Videos": [".mp4", ".mkv", ".mov", ".avi", ".flv"],
    "Audio": [".mp3", ".wav", ".aac", ".flac", ".ogg"],
    "Archives": [".zip", ".rar", ".tar", ".gz", ".7z"],
    "Scripts": [".py", ".js", ".sh", ".bat"]
    }

def organize(source_path):
    if not os.path.exists(source_path):
        print(f"the source path{source_path}does not exist")
        return
    for items in os.listdir(source_path):
        item_path=os.path.join(source_path,items)

        if os.path.isfile(item_path):
            moved=False
            for category,extensions in file_category.items():
                if items.lower().endswith(tuple(extensions)):
                    category_path=os.path.join(source_path,category)
                    if not os.path.exists(category_path):
                        os.makedirs(category_path)
                    shutil.move(item_path,os.path.join(category_path,items))
                    moved= True
                    break
            if not moved:
                other_path=os.path.join(source_path,"others")
                if not os.path.exists(other_path):
                    os.makedirs(other_path)
                shutil.move(item_path,os.path.join(other_path,items))
    print("Your File is Organized perfectly by different categories<<>>")
print("Welcome to File Organizer")
sourcepath=r"C:\Users\gokul\Downloads\organizer example"

organize(sourcepath)
