# Builds the two beehiiv files from index.html. Run: python3 -I make-snippet.py
#   beehiiv-snippet.html     -> paste in the HTML snippet block
#   beehiiv-header-css.html  -> paste in Email header > Custom code (plain CSS, no <style> tag; beehiiv drops <style> from snippets)
import re, pathlib
BASE = "https://raja-sheraz.github.io/new-year-2027/img/"
LIMIT = 102 * 1024  # Gmail cuts longer emails
here = pathlib.Path(__file__).resolve().parent
s = (here / "index.html").read_text()
style = re.search(r"<style>.*?</style>", s, re.S).group(0)
body = re.search(r"<body[^>]*>(.*)</body>", s, re.S).group(1).strip("\n")
names = set(re.findall(r"img/([\w.-]+)", body))
missing = sorted(n for n in names if not (here / "img" / n).exists())
assert not missing, f"images missing in img/: {missing}"
# Some Gmail phone apps drop all CSS and beehiiv's box then stays wider than the phone:
# this inline limit keeps our part inside the screen without any CSS (8px = beehiiv's own side padding)
# Phone readers with large text: never glue words together (no &nbsp; chains, no nowrap), one long
# line widens the whole email in the Gmail app
body = '<div class="fit" style="max-width:calc(100vw - 8px);word-break:break-word;overflow-wrap:anywhere;">\n' + body + "\n</div>"
out = (style + "\n" + body + "\n").replace('"img/', '"' + BASE)
assert "img/" not in out.replace(BASE, ""), "a local img/ path is left"
assert not re.search(r"issue-02|edition-02", out), "an old campaign or repo name is left"
assert "/magazine-2/" not in out, "a link to the Christmas repo is left"
todo = re.findall(r"TODO-[A-Z-]+", out)
# placeholders never reach an inbox: beehiiv has its own preview text field
out = re.sub(r'\s*<div style="display:none[^>]*>TODO-PREVIEW-TEXT</div>|<!-- TODO-[A-Z-]+ -->', "", out)
size = len(out.encode())
assert size < LIMIT, f"{size} bytes: Gmail will cut this email"
(here / "beehiiv-snippet.html").write_text(out)
# .aa and .w100pc are beehiiv's own boxes: fixed at the post width (560). 670 = the width the user chose (900 was tried in test 9 and looked too big)
css = " ".join(re.sub(r"img\{[^}]*\}", "", re.sub(r"</?style>|/\*.*?\*/", "", style, flags=re.S)).split()) + " .aa,.w100pc{width:100%!important;max-width:670px!important} .fit{max-width:100%!important} .aa .bodyWrapper{padding:0!important} .w,.w p,.w a,.w td{word-break:break-word!important;overflow-wrap:anywhere!important} @media only screen and (max-width:480px){ .w{padding-left:12px!important;padding-right:12px!important} }"
(here / "beehiiv-header-css.html").write_text(css + "\n")
print(f"written, {size} bytes, {len(names)} images")
if todo: print("NOT READY TO SEND, still open:", ", ".join(todo))
