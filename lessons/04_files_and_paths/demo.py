from pathlib import Path
from tempfile import TemporaryDirectory

from pysec.files import resolve_under

with TemporaryDirectory() as directory:
    root = Path(directory)
    print(resolve_under(root, "reports/today.txt"))
    try:
        resolve_under(root, "../../etc/passwd")
    except ValueError as error:
        print(f"Blocked traversal: {error}")
