"""Check the published book file list without a network call. Author: Adrian Dunkley."""
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def verify():
    manifest = json.loads((ROOT / "BOOK-FILES.json").read_text(encoding="utf-8"))
    errors = []
    for name, record in manifest["files"].items():
        file = (ROOT / name).resolve()
        if not file.is_relative_to(ROOT) or not file.is_file():
            errors.append("Missing or outside book: " + name)
            continue
        data = file.read_bytes()
        if "sha256" in record:
            ok = hashlib.sha256(data).hexdigest() == record["sha256"]
        else:
            header = ("blob " + str(len(data)) + chr(0)).encode()
            ok = hashlib.sha1(header + data, usedforsecurity=False).hexdigest() == record["git_blob"]
        if not ok or record.get("book_author") != "Adrian Dunkley":
            errors.append("Check revision or credit: " + name)
    print("Listed files:", len(manifest["files"]), "Issues:", len(errors))
    for error in errors:
        print(error)
    return int(bool(errors))


if __name__ == "__main__":
    raise SystemExit(verify())
