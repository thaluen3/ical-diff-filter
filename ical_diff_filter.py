import sys, urllib.request
url, needle = sys.argv[1], sys.argv[2]
matches = []
with urllib.request.urlopen(url) as resp:
    for raw in resp:
        line = raw.decode("utf-8", "ignore").strip()
        if line.startswith("SUMMARY:") and needle in line:
            matches.append(line.split(":", 1)[1])
for item in sorted(matches):
    print(item)