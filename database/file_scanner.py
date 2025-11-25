import os
import sys
from pathlib import Path
from typing import List, Dict


def get_files_from_directory(directory_path: str) -> List[Dict[str, str]]:
    """
    Gets a list of all files from the specified directory in the format:
    "filename", "extension", "full file path".
    
    Args:
        directory_path: Path to the directory for scanning
        
    Returns:
        List of dictionaries with file information
        
    Raises:
        ValueError: If the directory does not exist
    """
    if not os.path.exists(directory_path):
        raise ValueError(f"Directory does not exist: {directory_path}")

    if not os.path.isdir(directory_path):
        raise ValueError(f"The specified path is not a directory: {directory_path}")

    files_info = []
    directory = Path(directory_path)

    # Recursively traverse all files in the directory
    for file_path in directory.rglob('*'):
        # Skip directories and symlinks
        if file_path.is_file() and not file_path.is_symlink():
            # Get filename and extension
            name = file_path.stem
            extension = file_path.suffix[1:] if file_path.suffix else ''  # Remove the dot
            full_path = str(file_path.absolute())

            files_info.append({
                'name': name,
                'ext': extension,
                'path': full_path
            })

    return files_info


def main():
    """Main function to run the file scanner."""
    # Get the directory path from environment variable
    directory_path = os.getenv('SCAN_DIRECTORY')

    if not directory_path:
        print("Error: SCAN_DIRECTORY environment variable is not set", file=sys.stderr)
        sys.exit(1)

    try:
        files = get_files_from_directory(directory_path)

        print(f"Files found: {len(files)}")
        print("\nFile list:")
        print("-" * 80)

        # for file_info in files:
        #     print(f"Name: {file_info['filename']}")
        #     print(f"Extension: {file_info['extension']}")
        #     print(f"Path: {file_info['full file path']}")
        #     print("-" * 40)

    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
