import os
import shutil
from pathlib import Path

# Extension mapping dictionary
EXTENSION_MAP = {
    # Documents
    '.pdf': 'Documents',
    '.doc': 'Documents',
    '.docx': 'Documents',
    '.txt': 'Documents',
    '.xls': 'Documents',
    '.xlsx': 'Documents',
    '.ppt': 'Documents',
    '.pptx': 'Documents',
    '.csv': 'Documents',

    # Images
    '.jpg': 'Images',
    '.jpeg': 'Images',
    '.png': 'Images',
    '.gif': 'Images',
    '.bmp': 'Images',
    '.svg': 'Images',
    '.webp': 'Images',

    # Videos
    '.mp4': 'Videos',
    '.mkv': 'Videos',
    '.mov': 'Videos',
    '.avi': 'Videos',
    '.wmv': 'Videos',

    # Archives
    '.zip': 'Archives',
    '.rar': 'Archives',
    '.tar': 'Archives',
    '.gz': 'Archives',
    '.7z': 'Archives',

    # Code
    '.py': 'Code',
    '.js': 'Code',
    '.html': 'Code',
    '.css': 'Code',
    '.java': 'Code',
    '.c': 'Code',
    '.cpp': 'Code',
    '.json': 'Code',
    '.xml': 'Code',
}


def get_unique_destination(dest_path: Path) -> Path:
    """Handle naming collisions by appending (1), (2), etc."""
    if not dest_path.exists():
        return dest_path

    stem = dest_path.stem
    suffix = dest_path.suffix
    parent = dest_path.parent
    counter = 1

    while True:
        new_path = parent / f"{stem}_{counter}{suffix}"
        if not new_path.exists():
            return new_path
        counter += 1


def organize_directory(target_dir: str) -> None:
    """Organize files in target_dir into category subfolders."""
    target_path = Path(target_dir).expanduser().resolve()

    if not target_path.exists() or not target_path.is_dir():
        print(f"❌ Error: Directory '{target_path}' does not exist.")
        return

    print(f"📂 Scanning directory: {target_path}")

    summary = {
        'Documents': 0,
        'Images': 0,
        'Videos': 0,
        'Archives': 0,
        'Code': 0,
        'Other': 0,
    }
    total_relocated = 0
    total_skipped = 0

    try:
        entries = list(os.scandir(target_path))
    except PermissionError as e:
        print(f"❌ Permission denied accessing directory: {e}")
        return

    for entry in entries:
        # Skip subdirectories (including the ones we create) and symlinks
        if not entry.is_file(follow_symlinks=False):
            continue

        file_path = Path(entry.path)
        ext = file_path.suffix.lower()

        # Skip files without extensions or already organized folders
        category = EXTENSION_MAP.get(ext)
        if not category:
            summary['Other'] += 1
            total_skipped += 1
            continue

        category_dir = target_path / category
        try:
            category_dir.mkdir(exist_ok=True)
            dest_file = category_dir / file_path.name

            # Handle naming collision
            if dest_file.exists():
                dest_file = get_unique_destination(dest_file)
                print(f"⚠️ Collision resolved: {file_path.name} -> {dest_file.name}")

            # Move the file safely
            shutil.move(str(file_path), str(dest_file))
            summary[category] += 1
            total_relocated += 1

        except FileExistsError:
            print(f"⚠️ FileExistsError: Could not move {file_path.name}")
            total_skipped += 1
        except PermissionError:
            print(f"🔒 PermissionError: Access denied for {file_path.name}")
            total_skipped += 1
        except Exception as e:
            print(f"❌ Unexpected error moving {file_path.name}: {e}")
            total_skipped += 1

    # Formatted Execution Summary
    print("\n" + "=" * 45)
    print("         ORGANIZER EXECUTION SUMMARY")
    print("=" * 45)
    for cat, count in summary.items():
        if count > 0 or cat in ['Documents', 'Images', 'Videos', 'Archives', 'Code']:
            print(f"  {cat:<12}: {count} file(s)")
    print("-" * 45)
    print(f"  Total files relocated : {total_relocated}")
    print(f"  Total files skipped   : {total_skipped}")
    print("=" * 45)


if __name__ == "__main__":
    import sys
    # Accept directory via CLI argument or prompt the user
    if len(sys.argv) > 1:
        target = sys.argv[1]
    else:
        target = input("Enter the directory path to organize (e.g. ~/Downloads): ").strip()
        if not target:
            target = "."
    organize_directory(target)