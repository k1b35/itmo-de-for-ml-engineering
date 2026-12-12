import csv
import io
from pathlib import Path
from urllib.request import urlopen
from zipfile import ZipFile

URL = "https://archive.ics.uci.edu/static/public/53/iris.zip"
path = Path("data/raw/iris.csv")
with urlopen(URL, timeout=45) as response:
    with ZipFile(io.BytesIO(response.read())) as archive:
        content = archive.read("iris.data").decode("ascii").strip()
rows = list(csv.reader(content.splitlines()))
if (
    len(rows) != 150
    or any(len(row) != 5 for row in rows)
    or len({r[-1] for r in rows}) != 3
):
    raise ValueError("Unexpected Iris schema")
for row in rows:
    list(map(float, row[:4]))
path.parent.mkdir(parents=True, exist_ok=True)
path.write_text(content + "\n", encoding="ascii", newline="\n")
print(URL, path, len(rows), "samples", path.stat().st_size, "bytes")
