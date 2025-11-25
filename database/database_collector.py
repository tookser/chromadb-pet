from typing import List, Dict

from database.file_scanner import get_files_from_directory

def get_database(path: str) -> List[Dict[str, str]]:
    files = get_files_from_directory(path)
    print(f'Number of files: {len(files)}')
    return files