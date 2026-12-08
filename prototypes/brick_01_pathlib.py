from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent

FILE_PATH = SCRIPT_DIR.parent / "data" / "sample_clause.txt"

print("resolved path: ", FILE_PATH)
print("file path exists: ", FILE_PATH.exists())

if FILE_PATH.exists():
    content = FILE_PATH.read_text(encoding="utf-8")
    print("file content: ", content)
else:
    print("file does not exist")