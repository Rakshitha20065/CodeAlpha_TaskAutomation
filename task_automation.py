import os
import shutil

# File Organizer - CodeAlpha Internship

source_folder = "To_Organize"

file_types = {
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "Documents": [".pdf", ".docx", ".doc", ".txt"],
    "Videos": [".mp4", ".mkv", ".avi"],
    "Audio": [".mp3", ".wav"],
    "Others": []
}

os.makedirs(source_folder, exist_ok=True)

print("================================")
print("      FILE ORGANIZER")
print("================================")

for file_name in os.listdir(source_folder):

    file_path = os.path.join(source_folder, file_name)

    if os.path.isfile(file_path):

        extension = os.path.splitext(file_name)[1].lower()

        destination_folder = "Others"

        for folder, extensions in file_types.items():
            if extension in extensions:
                destination_folder = folder
                break

        target_folder = os.path.join(source_folder, destination_folder)
        os.makedirs(target_folder, exist_ok=True)

        destination_path = os.path.join(target_folder, file_name)

        if os.path.exists(destination_path):
            print("Skipped duplicate:", file_name)
            continue

        shutil.move(file_path, destination_path)

        print("Moved:", file_name, "to", destination_folder)

print("\nFile organization completed successfully!")