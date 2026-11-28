import os
import shutil

# Folder containing files to organize
source_folder = "Test_Files"

# Create folders for different file types
folders = {
    "Images": [".png", ".jpg", ".jpeg", ".gif"],
    "Documents": [".pdf", ".docx", ".doc", ".txt"],
    "Videos": [".mp4", ".avi", ".mkv"],
    "Audio": [".mp3", ".wav"],
    "Others": []
}

# Create destination folders
for folder in folders:
    folder_path = os.path.join(source_folder, folder)
    os.makedirs(folder_path, exist_ok=True)

# Organize files
for filename in os.listdir(source_folder):

    file_path = os.path.join(source_folder, filename)

    # Skip folders
    if os.path.isdir(file_path):
        continue

    # Get file extension
    extension = os.path.splitext(filename)[1].lower()

    moved = False

    # Find appropriate folder
    for folder, extensions in folders.items():
        if extension in extensions:
            destination = os.path.join(source_folder, folder, filename)
            shutil.move(file_path, destination)

            print(f"Moved: {filename} → {folder}")
            moved = True
            break

    # Move unknown file types to Others
    if not moved:
        destination = os.path.join(source_folder, "Others", filename)
        shutil.move(file_path, destination)

        print(f"Moved: {filename} → Others")

print("\n✅ File organization completed successfully!")