"""Unisce all'indice delle missioni i dati di metabot.gg (WoW Forever): livelli veri, missioni mancanti
e catene. Da lanciare una volta sola quando si aggiornano metabot-*.txt e catene.txt.

Formato metabot-*.txt: id_base36|livello|b(se di entrambe le fazioni)|parte/totale|xp|zona_base36|nome
"""
import json, os, re

QUI = os.path.dirname(os.path.abspath(__file__))
DOCS = os.path.join(QUI, '..', '..', 'docs')
ZONE = ['tirisfal-glades', 'silverpine-forest', 'undercity', 'hillsbrad-foothills', 'arathi-highlands', 'stranglethorn-vale',
        'alterac-mountains', 'swamp-of-sorrows', 'badlands', 'the-hinterlands', 'searing-gorge', 'blasted-lands', 'burning-steppes',
        'western-plaguelands', 'eastern-plaguelands', 'durotar', 'mulgore', 'the-barrens', 'thunder-bluff', 'stonetalon-mountains',
        'ashenvale', 'thousand-needles', 'desolace', 'orgrimmar', 'dustwallow-marsh', 'feralas', 'tanaris', 'ungoro-crater',
        'felwood', 'azshara', 'winterspring', 'moonglade', 'silithus']
NOMI = {'ungoro-crater': "Un'Goro Crater"}


def nome_zona(slug):
    return NOMI.get(slug) or ' '.join(w if w == 'of' else w.capitalize() for w in slug.split('-'))


mb = {}
for f in sorted(os.listdir(QUI)):
    if f.startswith('metabot-') and f.endswith('.txt'):
        for r in open(os.path.join(QUI, f), encoding='utf-8').read().splitlines():
            p = (r + '||||||').split('|')
            mb[int(p[0], 36)] = {'l': int(p[1] or 0), 'b': p[2] == 'b', 'ch': p[3], 'x': p[4],
                                 'z': nome_zona(ZONE[int(p[5], 36)]) if p[5] else '', 'n': p[6]}

idx_path = os.path.join(DOCS, 'indice-missioni.txt')
righe = open(idx_path, encoding='utf-8').read().splitlines()
noti, fuori, corretti = set(), [], 0
for r in righe:
    p = r.split('|')
    q = int(p[0]); noti.add(q)
    m = mb.get(q)
    if m and m['l'] and p[2] in ('', '0'):
        p[2] = str(m['l']); corretti += 1
    fuori.append('|'.join(p))
nuovi = 0
for q, m in sorted(mb.items()):
    if q not in noti and m['n'] and m['l']:
        fuori.append(f"{q}|{m['n']}|{m['l']}|0|{m['x'] or 0}|{m['z']}|0||")
        nuovi += 1
open(idx_path, 'w', encoding='utf-8').write('\n'.join(fuori) + '\n')

# catene: catene.txt ha righe "id1,id2,...#premio finale" (id in base 36)
cat_path = os.path.join(QUI, 'catene.txt')
catene = []
if os.path.exists(cat_path):
    for r in open(cat_path, encoding='utf-8').read().splitlines():
        ids, sep, premio = r.partition('#')
        tok = [x for x in ids.split(',') if x]
        # id in base 36; l'ultimo prima di '#' è in base 10 (oggetto finale della catena)
        lst = [int(x, 36) for x in tok[:-1]] + ([int(tok[-1])] if sep else [int(tok[-1], 36)])
        if len(lst) > 1:
            catene.append({'q': lst, 'premio': premio})
parti = {q: m['ch'] for q, m in mb.items() if m['ch']}
tipi = {}
tp = os.path.join(QUI, 'tipi.txt')  # missioni non da soli: D dungeon, G gruppo, P PvP, R raid
if os.path.exists(tp):
    for r in open(tp, encoding='utf-8').read().strip().splitlines():
        k, v = r.split(':', 1)
        tipi[k] = [int(x, 36) for x in v.split(',') if x]
json.dump({'catene': catene, 'parti': parti, 'tipi': tipi}, open(os.path.join(DOCS, 'catene.json'), 'w', encoding='utf-8'),
          ensure_ascii=False, separators=(',', ':'))
print(f'Livelli corretti: {corretti}, missioni nuove: {nuovi}, catene: {len(catene)}, missioni in catena: {len(parti)}')
