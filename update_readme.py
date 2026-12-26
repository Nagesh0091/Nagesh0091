import json, os, re, urllib.request

USER = "Nagesh0091"
req = urllib.request.Request(f"https://api.github.com/users/{USER}/repos?sort=pushed&per_page=20")
if os.getenv("GITHUB_TOKEN"):
    req.add_header("Authorization", "Bearer " + os.environ["GITHUB_TOKEN"])
repos = json.load(urllib.request.urlopen(req))
repos = [r for r in repos if not r["fork"] and r["name"] != USER][:5]
rows = "\n".join(f"- [{r['name']}]({r['html_url']}) · {r['language'] or 'Docs'} · {r['pushed_at'][:10]}" for r in repos)
text = open("README.md", encoding="utf-8").read()
text = re.sub(r"(<!--RECENT:START-->).*?(<!--RECENT:END-->)", lambda m: f"{m[1]}\n{rows}\n{m[2]}", text, flags=re.S)
open("README.md", "w", encoding="utf-8").write(text)
