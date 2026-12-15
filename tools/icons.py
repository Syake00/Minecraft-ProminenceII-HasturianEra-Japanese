"""Custom-font icon glyphs (CJK compatibility ideographs U+F900.., private use area, etc.) must survive
translation byte-for-byte. Translators/tools often normalize them to the unified kanji or drop them.
repair(en, ja) puts them back, using the surrounding text of each icon in the English string."""
import json, os, unicodedata
ICONS = set(json.load(open(os.path.join(os.path.dirname(__file__), 'icon_chars.json'), encoding='utf-8')))
def icons_of(s): return sorted(c for c in s if c in ICONS)
def repair(en, ja):
    if icons_of(en) == icons_of(ja):
        return ja
    if not ''.join(c for c in en if c not in ICONS).strip():
        return en  # icon-only string
    out = ja
    for idx, c in enumerate(en):
        if c not in ICONS: continue
        need = en.count(c) - out.count(c)
        if need <= 0: continue
        uni = unicodedata.normalize('NFC', c)
        left = en[max(0, idx - 2):idx]; right = en[idx + 1:idx + 3]
        # 1) normalized form sitting in the same context -> swap back
        if uni != c:
            for pat in (left + uni + right, left + uni, uni + right):
                p = out.find(pat)
                if p >= 0:
                    q = p + pat.index(uni); out = out[:q] + c + out[q + 1:]; break
            else:
                p = out.find(uni)
                if p >= 0: out = out[:p] + c + out[p + 1:]
            if out.count(c) >= en.count(c): continue
        # 2) dropped: re-insert between the same neighbours
        for l, r in ((left, right), (left, right[:1]), (left[-1:], right[:1]), (left, '')):
            if not l and not r: continue
            p = out.find(l + r)
            if p >= 0:
                q = p + len(l); out = out[:q] + c + out[q:]; break
        else:
            out = c + out if idx < len(en) / 2 else out + c
    return out
