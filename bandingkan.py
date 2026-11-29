import json

awal = json.load(open("scan-awal.json", encoding="utf-8"))["summary"]
fix = json.load(open("scan-setelah-fix.json", encoding="utf-8"))["summary"]

print("PASSED meningkat :", awal["passed"], "->", fix["passed"])
print("FAILED berkurang :", awal["failed"], "->", fix["failed"])