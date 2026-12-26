"""Finds and saves free pictures from Wikimedia Commons (public domain and CC0 only).

  python photos.py find "octopus engraving" ["moon photograph" ...]
  python photos.py get <reel folder> <short name> "Exact file name.jpg" [width]

get saves photos/<short name>.jpg and adds one line with the licence and link to photo-sources.txt.
Ask the user before downloading. The site limits fast requests, so there is a pause between them.
"""
import sys, os, re, json, time, urllib.request, urllib.parse
API = 'https://commons.wikimedia.org/w/api.php?'; UA = {'User-Agent': 'image-search-script/1.0'}
FREE = ('public', 'cc0', 'no restr', 'pdm')
def ask(**q):
    for wait in (0, 15, 40, 60):
        time.sleep(wait)
        try:
            r = json.load(urllib.request.urlopen(urllib.request.Request(API + urllib.parse.urlencode(dict(action='query', format='json', prop='imageinfo', iiprop='url|size|extmetadata', iiextmetadatafilter='LicenseShortName|Artist', **q)), headers=UA), timeout=40))
            if 'error' not in r: return r
            err = r['error'].get('info')
        except Exception as e: err = e
    sys.exit(f'Wikimedia Commons did not answer: {err}')
lic = lambda i: str(i['extmetadata'].get('LicenseShortName', {}).get('value', ''))
free = lambda i: any(k in lic(i).lower() for k in FREE)
if sys.argv[1:2] == ['find'] and len(sys.argv) > 2:
    for n, q in enumerate(sys.argv[2:]):
        if n: time.sleep(8)
        P = sorted(ask(generator='search', gsrsearch='filetype:bitmap haslicense:unrestricted ' + q, gsrnamespace=6, gsrlimit=40).get('query', {}).get('pages', {}).values(), key=lambda p: p['index']); print('##', q)
        F = [(p, p['imageinfo'][0]) for p in P if p.get('imageinfo') and free(p['imageinfo'][0])]
        if not F: print('  nothing free found, try fewer or other words')
        for p, i in F: print(f"  {p['title'][5:]} | {lic(i)} | {i['width']}x{i['height']}")
elif sys.argv[1:2] == ['get'] and len(sys.argv) > 4:
    root, name, title = sys.argv[2:5]; width = sys.argv[5] if len(sys.argv) > 5 else None
    if not re.fullmatch(r'[a-z0-9_]+', name): sys.exit('Use a short name with small letters and numbers only.')
    p = next(iter(ask(titles='File:' + title)['query']['pages'].values()))
    if 'imageinfo' not in p: sys.exit(f'There is no file called {title}')
    i = p['imageinfo'][0]
    if not free(i): sys.exit(f'{title} is "{lic(i)}", not free to use without conditions. Choose another picture.')
    u = 'https://commons.wikimedia.org/wiki/Special:FilePath/' + urllib.parse.quote(title.replace(' ', '_')) + (f'?width={width}' if width and int(width) < i['width'] else '')
    ext = '.png' if title.lower().endswith('.png') else '.jpg'; os.makedirs(os.path.join(root, 'photos'), exist_ok=True); f = os.path.join(root, 'photos', name + ext)
    time.sleep(3); d = urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=120).read(); open(f, 'wb').write(d)
    who = re.sub(r'<[^>]+>|\s+', ' ', str(i['extmetadata'].get('Artist', {}).get('value', ''))).strip()
    open(os.path.join(root, 'photo-sources.txt'), 'a').write(f"{name}: {title} | {who} | {lic(i)} | https://commons.wikimedia.org/wiki/File:{urllib.parse.quote(title.replace(' ', '_'))}\n"); print(f'{f}  {len(d) // 1024} KB, {lic(i)}')
else: sys.exit(__doc__)
