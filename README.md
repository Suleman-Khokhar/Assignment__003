# Search Engine — Data Structures Comparison

A small search engine that indexes and searches a set of Wikipedia pages, built
to compare five different data structures: Linked List, BST, AVL Tree, Hash
Table, and Trie.

## How it works

1. Each URL in `search_engine/data/dataset.txt` is scraped and its words counted.
2. Words are inserted into an index (URL + how many times it appeared).
3. You pick a data structure, then search it — results are ranked by frequency.

## Project structure

```
Search-engine/
├── data/
│   └── cache/                  # Scraped page cache (created on run)
└── search_engine/
    ├── data/
    │   └── dataset.txt         # Source URLs to index
    ├── process/                # Assignment brief + notes
    │   ├── Assignment 3.docx
    │   ├── Assignment 3.pdf
    │   └── process.txt
    ├── src/
    │   ├── main.py              # Interactive CLI entry point
    │   ├── parser.py            # Scrapes + tokenizes pages
    │   ├── utils.py             # Timing helpers
    │   ├── ds_linkedlist.py
    │   ├── ds_bst.py
    │   ├── ds_avl.py
    │   ├── ds_hashtable.py
    │   ├── ds_trie.py
    │   └── workflow.txt
    └── tests/
        └── output.txt          # Sample run output for all 5 structures
```

## Setup

```bash
git clone https://github.com/Suleman-Khokhar/Search-engine.git
cd Search-engine
python -m venv venv
source venv/bin/activate      # on Windows: venv\Scripts\activate
pip install requests beautifulsoup4 lxml tqdm
```

## Usage

```bash
cd search_engine/src
python main.py
```

Pick a data structure (1–5), wait for the dataset to load, then search:

```
Select mode:
1. Linked List
2. Binary Search Tree
3. AVL Tree
4. Hash Table
5. Trie
> 5

Enter keyword to search (or 'exit'): south

20 result(s) found in 0 seconds and 38 microseconds:
- https://en.m.wikipedia.org/wiki/South_Asia (appears 310 times)
- https://en.m.wikipedia.org/wiki/Pakistan (appears 89 times)
...
```
