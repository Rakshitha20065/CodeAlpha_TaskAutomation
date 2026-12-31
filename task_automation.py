
import os
import shutil

# ============================================
# CODEALPHA INTERNSHIP - SMART FILE ORGANIZER
# ============================================

SOURCE_FOLDER = "To_Organize"

FILE_TYPES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".webp"],
    "Documents": [".pdf", ".docx", ".doc", ".txt", ".pptx", ".xlsx"],
    "Videos": [".mp4", ".mkv", ".avi", ".mov"],
    "Audio": [".mp3", ".wav", ".aac"],
    "Others": []
}


def create_sample_files():
    """Create sample files when the folder is empty."""

    samples = [
        "sample_photo.jpg",
        "sample_notes.txt",
        "sample_song.mp3",
        "sample_video.mp4",
        "sample_data.csv"
    ]

    for filename in samples:
        path = os.path.join(SOURCE_FOLDER, filename)

        if not os.path.exists(path):
            with open(path, "w") as file:
                file.write("Sample file for testing the organizer.")


def organize_files():

    print("\n" + "=" * 55)
    print("             SMART FILE ORGANIZER")
    print("               CODEALPHA PROJECT")
    print("=" * 55)

    os.makedirs(SOURCE_FOLDER, exist_ok=True)

    files = os.listdir(SOURCE_FOLDER)

    file_count = sum(
        os.path.isfile(os.path.join(SOURCE_FOLDER, f))
        for f in files
    )

    if file_count == 0:
        print("\nFolder is empty.")
        print("Creating sample files for demonstration...\n")
        create_sample_files()

    summary = {folder: 0 for folder in FILE_TYPES}
    skipped = 0
    errors = 0

    files = os.listdir(SOURCE_FOLDER)

    print("\nStarting file organization...\n")

    for file_name in files:

        file_path = os.path.join(SOURCE_FOLDER, file_name)

        if not os.path.isfile(file_path):
            continue

        extension = os.path.splitext(file_name)[1].lower()
        destination_folder = "Others"

        for folder, extensions in FILE_TYPES.items():
            if extension in extensions:
                destination_folder = folder
                break

        target_folder = os.path.join(
            SOURCE_FOLDER, destination_folder
        )

        os.makedirs(target_folder, exist_ok=True)

        destination_path = os.path.join(
            target_folder, file_name
        )

        if os.path.exists(destination_path):
            print(f"[SKIPPED] {file_name} - Duplicate")
            skipped += 1
            continue

        try:
            shutil.move(file_path, destination_path)
            summary[destination_folder] += 1

            print(
                f"[SUCCESS] {file_name} "
                f"-> {destination_folder}"
            )

        except OSError as error:
            print(f"[ERROR] {file_name}: {error}")
            errors += 1

    total_moved = sum(summary.values())

    print("\n" + "=" * 55)
    print("                 FINAL REPORT")
    print("=" * 55)

    for folder, count in summary.items():
        print(f"{folder:<18}: {count} file(s)")

    print("-" * 55)
    print(f"Total files moved : {total_moved}")
    print(f"Files skipped     : {skipped}")
    print(f"Errors            : {errors}")
    print("=" * 55)

    if errors == 0:
        print("\nSTATUS: ORGANIZATION COMPLETED SUCCESSFULLY!")
    else:
        print("\nSTATUS: COMPLETED WITH ERRORS.")

    print("\nThank you for using Smart File Organizer!")


if __name__ == "__main__":
    organize_files()
