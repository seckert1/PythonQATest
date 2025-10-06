import os
from app.compare import Compare

def load_file(filename: str) -> list[str]:
    filepath = os.path.join(os.path.dirname(__file__), "Data", filename)
    with open(filepath, "r", encoding="utf-8") as f:
        lines = f.readlines() 
    return lines

def main():
    # Load both files into memory
    database_names = load_file("DatabaseNames.txt")
    list_names = load_file("ListNames.txt")

    comparer = Compare()
    results = comparer.compare(database_names, list_names)

    # print(f"✅ Compare complete. Found {len(results)} differences.")

if __name__ == "__main__":
    main()