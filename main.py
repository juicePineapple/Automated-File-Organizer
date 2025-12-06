import os
import shutil
from pathlib import Path

# --- CONFIGURATION ---
# Change this path to the folder you want to clean up
# Example: r"C:\Users\YourName\Downloads" or "/Users/YourName/Downloads"
TARGET_DIR = r"./test_folder" 

# Define where files should go based on extension
DIRECTORIES = {
    "Images":    [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg"],
    "Documents": [".pdf", ".docx", ".txt", ".xlsx", ".pptx", ".csv"],
    "Archives":  [".zip", ".rar", ".tar", ".gz", ".7z"],
    "Scripts":   [".py", ".js", ".go", ".cs", ".html", ".sh"],
    "Audio":     [".mp3", ".wav", ".flac"],
    "Video":     [".mp4", ".mkv", ".mov", ".avi"]
}

def organize_files(directory):
    path = Path(directory)
    
    if not path.exists():
        print(f"Error: Directory '{directory}' does not exist.")
        return

    print(f"Scanning: {directory}...\n")
    
    # Create sub-folders if they don't exist
    for folder_name in DIRECTORIES.keys():
        folder_path = path / folder_name
        folder_path.mkdir(exist_ok=True)
        
    count = 0
    
    # Iterate over files in the directory
    for file in path.iterdir():
        if file.is_file() and not file.name.startswith('.'):
            file_ext = file.suffix.lower()
            moved = False
            
            # Check extension against our dictionary
            for folder, extensions in DIRECTORIES.items():
                if file_ext in extensions:
                    destination = path / folder / file.name
                    
                    # Handle duplicate filenames by renaming
                    if destination.exists():
                        timestamp = os.path.getmtime(file)
                        new_name = f"{file.stem}_{int(timestamp)}{file.suffix}"
                        destination = path / folder / new_name

                    shutil.move(str(file), str(destination))
                    print(f"Moved: {file.name} -> {folder}/")
                    moved = True
                    count += 1
                    break
            
            # Optional: Move unknown files to an 'Others' folder
            if not moved:
                other_dir = path / "Others"
                other_dir.mkdir(exist_ok=True)
                shutil.move(str(file), str(other_dir / file.name))
                print(f"Moved: {file.name} -> Others/")
                count += 1

    print(f"\nDone! Organized {count} files.")

if __name__ == "__main__":
    # Safety check to prevent running in critical system folders accidentally
    confirm = input(f"Organize files in '{TARGET_DIR}'? (y/n): ")
    if confirm.lower() == 'y':
        organize_files(TARGET_DIR)
    else:
        print("Operation cancelled.")
