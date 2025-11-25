"""
Example library for querying files using ChromaDB.

This module provides a command-line interface for searching through
a collection of files indexed in ChromaDB using semantic search.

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

from example_library_funcs import get_collection, get_client, print_query_result

if __name__ == "__main__":
    collection = get_collection(get_client())
    query_text = input("Input your query...")

    results = collection.query(
        query_texts=[query_text],
        n_results=5,
        # where={"metadata_field": "is_equal_to_this"}, # optional filter
        # where_document={"$contains":"search_string"}  # optional filter
    )
    print_query_result(results)
