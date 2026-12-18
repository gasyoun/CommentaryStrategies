import hashlib,json,subprocess,sys
from html.parser import HTMLParser
from pathlib import Path
from reviewer_view import render
from copy import deepcopy


def raw(d):
    return json.dumps(d, ensure_ascii=False, separators=(",", ":")).encode()


ids=[f"R{i:03}" for i in range(133,0,-1)]
manifest={"format":"w1a-blind-proof/1","card_ids":ids}
records=[{"review_id":i,"text":"Фикстура <пример> & \"кавычки\""} for i in ids]
m,r=raw(manifest),raw(records)
Path("manifest.json").write_bytes(m)
Path("records.json").write_bytes(r)
args=[sys.executable,"-B","reviewer_view.py","manifest.json","records.json"]
subprocess.run([*args,"view.html"],check=True)
subprocess.run([*args,"view2.html"],check=True)
html=Path("view.html").read_bytes()
assert html==Path("view2.html").read_bytes()==render(m,r)

class Shape(HTMLParser):
    def __init__(self):
        super().__init__()
        self.head=[]
        self.tag=None
    def handle_starttag(self,tag,attrs):
        assert tag in {"html","meta","title","main","article","h2","pre"}
        assert not attrs or (tag,attrs) in [("html",[("lang","ru")]),("meta",[("charset","utf-8")])]
        self.tag=tag
    def handle_endtag(self,tag):
        self.tag=None
    def handle_data(self,data):
        if self.tag=="h2":
            self.head.append(data)
        if self.tag=="pre":
            assert data==records[0]["text"]

s=Shape();s.feed(html.decode());assert s.head==ids
assert b"&lt;" in html and b"&amp;" in html
for term in (b"review_id",b"card_ids",b"stratum",b"origin",b"script",b"legend",b"submit"):
    assert term not in html

def reject(m,r):
    try:
        render(m,r)
    except ValueError:
        return
    raise AssertionError("accepted malformed input")

for invalid in (
    records[:-1], list(reversed(records)), records+[records[0]],
    [{**records[0],"stratum":"A"},*records[1:]],
    [{**records[0],"text":None},*records[1:]],
    [{**records[0],"review_id":"R999"},*records[1:]],
):
    reject(m,raw(invalid))
for invalid in (
    {**manifest,"model":"stub"},
    {**manifest,"format":"wrong"},
    {**manifest,"card_ids":[ids[0],*ids[:-1]]},
    {**manifest,"card_ids":["sensitive_name",*ids[1:]]},
):
    reject(raw(invalid),r)
reject(m,b'[{"review_id":"R133","review_id":"R133","text":""}]')
reject(m,b'\xff')
Path("bad.json").write_bytes(raw(list(reversed(records))))
bad=subprocess.run([sys.executable,"-B","reviewer_view.py","manifest.json","bad.json","bad.html"],capture_output=True)
assert bad.returncode==1 and not Path("bad.html").exists()
again=subprocess.run([*args,"view.html"],capture_output=True)
assert again.returncode==1 and Path("view.html").read_bytes()==html
print("PASS: order, escaped text, static tags, determinism, 12 invalid input cases, CLI no output/overwrite")
