#!/usr/bin/env python3
"""
Example of using the file scanner.
"""

import os
from file_scanner import get_files_from_directory


def example_usage():
    """Example of using the file scanning function."""
    
    # Set environment variable for the example
    # In real usage, this variable should be set before running
    scan_directory = os.getenv('SCAN_DIRECTORY', '..')  # Default to current directory
    
    print(f"Scanning directory: {scan_directory}")
    print("=" * 60)
    
    try:
        files = get_files_from_directory(scan_directory)
        
        # Output in CSV format for convenience
        print("filename,extension,full file path")
        for file_info in files:
            print(f"{file_info['name']},{file_info['ext']},{file_info['path']}")
            
    except ValueError as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    example_usage()