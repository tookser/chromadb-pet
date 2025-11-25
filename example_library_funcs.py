"""
Utility functions for managing ChromaDB collections.

This module provides functions for creating and managing ChromaDB collections
that store file information for semantic search capabilities.

Copyright 2025 Ivan Belashkin

   Licensed under the Apache License, Version 2.0 (the "License");
   you may not use this file except in compliance with the License.
   You may obtain a copy of the License at

       http://www.apache.org/licenses/LICENSE-2.0

   Unless required by applicable law or agreed to in writing, software
   distributed under the License is distributed on an "AS IS" BASIS,
   WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
   See the License for the specific language governing permissions and
   limitations under the License.
"""

import os
import uuid
from typing import List, Dict

import chromadb
from chromadb import Settings, QueryResult

from database.database_collector import get_database


def fill_collection(collection) -> None:
    """
    Populate a ChromaDB collection with file information.
    
    Args:
        collection: ChromaDB collection to populate
    """
    database = get_database(path=os.getenv("FOLDER"))
    documents: List[str] = [el['name'] for el in database]
    metadatas: List[Dict] = [
        {"ext": el['ext'].lower(), "path": el['path']}
        for el in database
    ]
    ids: List[str] = [str(uuid.uuid4()) for el in database]
    assert len(documents) == len(metadatas) == len(ids)
    collection.add(
        documents=documents,
        metadatas=metadatas,
        ids=ids,
    )


def get_client():
    """
    Create and return a ChromaDB persistent client.
    
    Returns:
        ChromaDB client instance with telemetry disabled
    """
    client = chromadb.PersistentClient(settings=Settings(anonymized_telemetry=False))
    return client


def get_collection(client) -> chromadb.Collection:
    """
    Get or create a ChromaDB collection.
    
    Args:
        client: ChromaDB client instance
        
    Returns:
        ChromaDB collection instance
    """
    if client.count_collections() == 0:
        collection = client.create_collection("my-library")
        fill_collection(collection)
    else:
        collection = client.get_collection("my-library")
    return collection


def print_query_result(results: QueryResult) -> None:
    """
    Print formatted query results from ChromaDB.
    
    Args:
        results: QueryResult object containing search results
    """
    print(f'total: {len(results['ids'][0])}')
    print('----------')
    for i in range(len(results['ids'][0])):
        print(results['documents'][0][i])
        print(results['metadatas'][0][i]['ext'])
        print(results['metadatas'][0][i]['path'])
        print(results['ids'][0][i])
        print()
        print('----------')
