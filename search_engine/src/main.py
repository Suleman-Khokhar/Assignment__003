

from parser import build_url_word_counters
from ds_hashtable import Index as HashIndex
from ds_trie import Index as TrieIndex
from ds_linkedlist import Index as LLIndex
from ds_bst import Index as BSTIndex
from ds_avl import Index as AVLIndex
from utils import now, format_duration


MODE_MAP = {
    1: LLIndex,
    2: BSTIndex,
    3: AVLIndex,       
    4: HashIndex,
    5: TrieIndex
}



# ________Load dataset into engine_______
def load_into_index(index, urls, url_to_counter):
    """
    Inserts all keywords from all URLs into the index
    """
    for url in urls:
        counter = url_to_counter[url]
        for word, count in counter.items():
            index.insert(word, url, count)


# ________Search loop________
def search_loop(index):
    """
    Allows user to enter multiple keywords until they type 'exit'
    """
    while True:
        query = input("\nEnter keyword to search (or 'exit'): ").strip().lower()
        if query == "exit":
            print("Exiting search engine...")
            break

        t0 = now()
        results = index.search(query)
        t1 = now()

        if not results:
            print(f"No results found for '{query}'.")
            continue

        print(f"\n{len(results)} result(s) found in {format_duration(t0, t1)}:")
        for url, count in results:
            print(f"- {url} (appears {count} times)")


# ___________main function___________
def main():
    print("Select mode:")
    print("1. Linked List")
    print("2. Binary Search Tree")
    print("3. AVL Tree")
    print("4. Hash Table")
    print("5. Trie")

    try:
        mode = int(input("> "))
    except ValueError:
        print("Invalid input. Defaulting to Linked List.")
        mode = 1

    IndexClass = MODE_MAP.get(mode)
    if not IndexClass:
        print("Selected mode not implemented. Exiting.")
        return

    print(f"\nUsing data structure: {IndexClass.ds_name}")

    # Load dataset file
    dataset_file = "/home/anonymous/Documents/Assignment_003/search_engine/data/dataset.txt"
    print("Loading files...")

    t0 = now()
    urls, url_to_counter = build_url_word_counters(dataset_file, cache_dir="data/cache")
    index = IndexClass()
    load_into_index(index, urls, url_to_counter)
    t1 = now()

    print(f"Files loaded successfully. {len(urls)} URLs loaded in {format_duration(t0, t1)}.")

    # Search queries
    search_loop(index)


# run
if __name__ == "__main__":
    main()
