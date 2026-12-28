"""Rebuild the game folder. Put both repos side by side (R_SCHEDULE1_SRC1, R_SCHEDULE1_SRC2), run: python join_src.py <out_dir>"""
import os, sys, json
here = os.path.dirname(os.path.abspath(__file__)); root = os.path.dirname(here)
m = json.load(open(os.path.join(here, "manifest.json")))
out = sys.argv[1]
for e in m["files"]:
    dst = os.path.join(out, e["path"]); os.makedirs(os.path.dirname(dst), exist_ok=True)
    with open(dst, "wb") as o:
        for repo, name in e["pieces"]:
            o.write(open(os.path.join(root, m["repos"][repo], "data", name), "rb").read())
    assert os.path.getsize(dst) == e["size"], e["path"]
print("ok")
