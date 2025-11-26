# ChromaDB File Search Project

A small pet project demonstrating file search capabilities using [ChromaDB](https://github.com/chroma-core/chroma).

## Overview

This project provides a semantic search system for files stored on your local filesystem. It uses ChromaDB to create embeddings of file names and metadata, allowing for intelligent searching based on content meaning rather than just exact filename matches.

## Installation

1. Clone the repository:
```bash
git clone https://github.com/tookser/chromadb-pet.git
cd chromadb-pet
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Usage

```bash
python example_library.py
```

Enter text, and the system will return the files based on semantic similarity.

## Example

```
Input your query... python configuration files
total: 5
----------
setup.py
py
/home/user/project/setup.py
uuid-string-1
----------
requirements.txt
txt
/home/user/project/requirements.txt
uuid-string-2
----------
...
----------
```

## Technical Details

The project works by:

1. Scanning the specified directory recursively using [`file_scanner.py`](database/file_scanner.py)
2. Collecting file metadata (name, extension, path) via [`database_collector.py`](database/database_collector.py)
3. Creating embeddings and storing them in ChromaDB using [`example_library_funcs.py`](example_library_funcs.py)
4. Performing semantic searches when queried through [`example_library.py`](example_library.py) functions.

## Dependencies

- `chromadb-no-telemetry`: Fork of vector database for storing embeddings [chroma](https://github.com/chroma-core/chroma) (fork doesn't contain telemetry).

## License

[Apache 2.0](LICENSE).