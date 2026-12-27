import re, requests

URL = "https://eakapm4n.ionizhyqudl.link/entry/static/js/evo-game.chat.7b338c3f.js"
r = requests.get(URL, timeout=30)
print("STATUS:", r.status_code, len(r.text))
js = r.text
for m in list(re.finditer(r"notification|subscribe|sockets/|auth|token|jwsh", js, re.I))[:30]:
    print("SNIP:", js[max(0, m.start()-100):m.start()+150].replace("\n", " "))
