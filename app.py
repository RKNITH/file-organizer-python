import os
import shutil

# Mapping of file extensions to folder names
FILE_TYPES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".tiff"],
    "Documents": [".pdf", ".docx", ".doc", ".txt", ".xlsx", ".pptx", ".csv"],
    "Audio": [".mp3", ".wav", ".aac", ".flac"],
    "Videos": [".mp4", ".mov", ".avi", ".mkv", ".flv"],
    "Archives": [".zip", ".rar", ".tar", ".gz", ".7z"],
    "Python": [".py"],
    "Others": []
}

def create_folder(path):
    """Create folder if it doesn't exist."""
    try:
        if not os.path.exists(path):
            os.makedirs(path)
    except Exception as e:
        print(f"Error creating folder {path}: {e}")

def move_file(file_path, dest_folder):
    """Move file to destination folder."""
    try:
        shutil.move(file_path, dest_folder)
        print(f"Moved: {file_path} -> {dest_folder}")
    except shutil.Error as e:
        print(f"File already exists in destination: {file_path}")
    except Exception as e:
        print(f"Error moving file {file_path}: {e}")

def organize_folder(folder_path):
    """Organize all files in the given folder."""
    if not os.path.exists(folder_path):
        print("Error: Folder does not exist.")
        return
    
    if not os.path.isdir(folder_path):
        print("Error: Provided path is not a folder.")
        return

    try:
        for item in os.listdir(folder_path):
            item_path = os.path.join(folder_path, item)

            # Skip directories
            if os.path.isdir(item_path):
                continue

            moved = False
            _, ext = os.path.splitext(item)
            ext = ext.lower()

            for folder, extensions in FILE_TYPES.items():
                if ext in extensions:
                    dest_folder = os.path.join(folder_path, folder)
                    create_folder(dest_folder)
                    move_file(item_path, dest_folder)
                    moved = True
                    break

            # Move unknown file types to 'Others'
            if not moved:
                dest_folder = os.path.join(folder_path, "Others")
                create_folder(dest_folder)
                move_file(item_path, dest_folder)
    except PermissionError:
        print("Error: Permission denied. Cannot access some files.")
    except Exception as e:
        print(f"Unexpected error: {e}")

def main():
    folder_path = input("Enter the path of the folder to organize: ").strip()
    organize_folder(folder_path)
    print("Organization complete!")

if __name__ == "__main__":
    main()
