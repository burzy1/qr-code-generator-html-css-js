from html.parser import HTMLParser
from pathlib import Path
class Scripts(HTMLParser):
    active = False
    parts = []
    def handle_starttag(self, tag, attrs):
        if tag == "script" and "src" not in dict(attrs): self.active = True
    def handle_endtag(self, tag):
        if tag == "script": self.active = False
    def handle_data(self, data):
        if self.active: self.parts.append(data)
p = Scripts()
p.feed(Path("index.html").read_text(encoding="utf-8"))
assert any(x.strip() for x in p.parts), "No inline JavaScript found"
Path("/tmp/qr-inline.js").write_text("\n".join(p.parts), encoding="utf-8")
