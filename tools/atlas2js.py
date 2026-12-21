import re, json, sys
src, out = sys.argv[1], sys.argv[2]
txt = open(src, encoding='utf-8').read()
names = {"Duchy of Gault":"gault","Duchy of Provent":"provent","Duchy of Puy":"puy","Kingdom of Alderwick":"alderwick",
"Kingdom of Dunmar":"dunmar","Kingdom of Erwyn":"erwyn","Tetrarchy of Khalor":"khalor","Tetrarchy of the Shatterlands":"shatterlands",
"Tetrarchy of Falenor":"falenor","Dwarven Holds of Altavira":"altavira","Free Towns of Hochmark":"hochmark","Wilds of Skarnwald":"skarnwald",
"County of Velstrad":"velstrad","Orc Hordes of Grom'dol":"gromdol","Kingdom of Carelia":"carelia","Frozen Realm of Borea":"borea"}
def clean(s):
    s = re.sub(r'\s+', ' ', s).strip()
    s = re.sub(r'(,\s*)+,', ',', s); s = re.sub(r'[,\s]+$', '', s)
    return s
parts = re.split(r'^# (.+)$', txt, flags=re.M)
atlas = {}
for i in range(1, len(parts), 2):
    title, body = parts[i].strip(), parts[i+1]
    if title not in names: continue
    body = body.split('## Adventures')[0]
    stats = []
    for m in re.finditer(r'^\|\s*\*\*(.+?)\*\*\s*\|([^\n]*)', body, re.M):
        k, v = m.group(1).strip(), clean(m.group(2).replace('|', ' '))
        if v: stats.append([k, v])
    desc_part, _, feat_part = body.partition('## Geographical Features')
    sections, cur = [], None
    for line in desc_part.splitlines():
        h = re.match(r'^#{3,4} (.+)', line)
        if h: cur = [h.group(1).strip(), []]; sections.append(cur); continue
        if line.startswith('>') and cur: cur[1].append(clean(line[1:]))
    groups, g, sub = [], None, None
    for line in feat_part.splitlines():
        h3 = re.match(r'^### (.+)', line); h4 = re.match(r'^#### (.+)', line)
        if h3: g = [h3.group(1).strip(), []]; groups.append(g); continue
        if h4 and g is not None: sub = [h4.group(1).strip(), []]; g[1].append(sub); continue
        m = re.match(r'^>\s*\*\*(.+?):\*\*\s*(.*)', line)
        if m and sub is not None:
            n, d = clean(m.group(1)), clean(m.group(2))
            if d: sub[1].append([n, d])
    for g in groups: g[1] = [s for s in g[1] if s[1]]
    atlas[names[title]] = {"stats": stats, "sections": [s for s in sections if s[1]], "features": [g for g in groups if g[1]]}
open(out, 'w', encoding='utf-8').write("// Generated from the Atlas of Terrae (full region texts). Regenerate with tools/atlas2js.py\nwindow.TERRAE_ATLAS = Object.assign(window.TERRAE_ATLAS || {}, " + json.dumps(atlas, ensure_ascii=False, indent=1) + ");\n")
print(len(atlas), sorted(atlas))
for k,v in atlas.items(): print(k, len(v['stats']), [s[0] for s in v['sections']], sum(len(s[1]) for g in v['features'] for s in g[1]))
