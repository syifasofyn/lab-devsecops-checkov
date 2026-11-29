import json, sys

for path in sys.argv[1:]:
    d = json.load(open(path, encoding="utf-8"))
    s = d["summary"]
    print("==", path, "==")
    print("PASSED :", s["passed"])
    print("FAILED :", s["failed"])
    for c in d["results"]["failed_checks"]:
        print(c["check_id"], "|", c["resource"], "|", c["file_line_range"], "|", c["check_name"])
    print()