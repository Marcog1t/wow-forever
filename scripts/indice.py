#!/usr/bin/env python3
"""Costruisce docs/indice-missioni.txt: tutte le missioni dell'Orda e neutrali di WoW Forever, livelli 1-60.

Legge le liste per zona di Wowhead (sezione Forever), una pagina alla volta e con pause,
per non sovraccaricare il sito. Salva solo dati di fatto: nome, livelli, esperienza, zona,
reputazione e id degli oggetti in ricompensa. Nessun testo delle missioni.

Formato di ogni riga: id|nome|livello|richiesto|xp|zona|n_oggetti_a_scelta|reputazioni|id_a_scelta|id_fissi
"""
import json, os, re, sys, time, urllib.error, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'docs', 'indice-missioni.txt')
BASE = 'https://www.wowhead.com/forever/quests/'
PAUSA = 4  # secondi tra una pagina e l'altra

ZONE = {
    'kalimdor': ['durotar', 'mulgore', 'the-barrens', 'stonetalon-mountains', 'ashenvale', 'thousand-needles',
                 'desolace', 'dustwallow-marsh', 'feralas', 'tanaris', 'azshara', 'felwood', 'ungoro-crater',
                 'silithus', 'winterspring', 'orgrimmar', 'thunder-bluff', 'moonglade', 'mount-hyjal'],
    'eastern-kingdoms': ['tirisfal-glades', 'silverpine-forest', 'hillsbrad-foothills', 'alterac-mountains',
                         'arathi-highlands', 'stranglethorn-vale', 'badlands', 'swamp-of-sorrows', 'the-hinterlands',
                         'searing-gorge', 'blasted-lands', 'burning-steppes', 'western-plaguelands',
                         'eastern-plaguelands', 'undercity', 'duskwood', 'wetlands', 'riverglades'],
}
# Nomi delle zone per i codici che Wowhead usa nelle liste
NOMI = {1: 'Dun Morogh', 3: 'Badlands', 4: 'Blasted Lands', 8: 'Swamp of Sorrows', 10: 'Duskwood', 11: 'Wetlands',
        12: 'Elwynn Forest', 14: 'Durotar', 15: 'Dustwallow Marsh', 16: 'Azshara', 17: 'The Barrens',
        25: 'Blackrock Mountain', 28: 'Western Plaguelands', 33: 'Stranglethorn Vale', 36: 'Alterac Mountains',
        38: 'Loch Modan', 40: 'Westfall', 44: 'Redridge Mountains', 45: 'Arathi Highlands', 46: 'Burning Steppes',
        47: 'The Hinterlands', 51: 'Searing Gorge', 85: 'Tirisfal Glades', 130: 'Silverpine Forest',
        139: 'Eastern Plaguelands', 141: 'Teldrassil', 148: 'Darkshore', 215: 'Mulgore', 267: 'Hillsbrad Foothills',
        331: 'Ashenvale', 357: 'Feralas', 361: 'Felwood', 400: 'Thousand Needles', 405: 'Desolace',
        406: 'Stonetalon Mountains', 440: 'Tanaris', 490: "Un'Goro Crater", 493: 'Moonglade', 616: 'Mount Hyjal',
        618: 'Winterspring', 1216: 'Timbermaw Hold', 1377: 'Silithus', 1497: 'Undercity', 1519: 'Stormwind City',
        1537: 'Ironforge', 1637: 'Orgrimmar', 1638: 'Thunder Bluff', 1657: 'Darnassus', 16591: 'Riverglades',
        16651: 'Desolace (nuova area)'}


def pagina(url):
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (jonny-companion; indice missioni personale)'})
    for tentativo in range(3):
        try:
            with urllib.request.urlopen(req, timeout=40) as r:
                return r.read().decode('utf-8', 'replace')
        except urllib.error.HTTPError as e:
            print(f'  {url}: HTTP {e.code}')
            if e.code in (403, 404):
                return None
            time.sleep(30 * (tentativo + 1))
        except Exception as e:
            print(f'  {url}: {e}')
            time.sleep(15)
    return None


def main():
    tutte = {}
    for cont, zone in ZONE.items():
        for z in zone:
            h = pagina(BASE + f'{cont}/{z}')
            time.sleep(PAUSA)
            if not h:
                continue
            m = re.search(r"new Listview\(\{template: 'quest'[\s\S]*?data:(\[[\s\S]*?\])\}\);", h)
            if not m:
                print(f'  {z}: nessuna lista')
                continue
            dati = json.loads(m.group(1))
            if len(dati) >= 1000:  # pagina sconosciuta: Wowhead mostra la lista generale
                print(f'  {z}: ignorata (lista generale)')
                continue
            for q in dati:
                tutte[q['id']] = q
            print(f'{z}: {len(dati)} missioni')
    righe = []
    for q in sorted(tutte.values(), key=lambda q: q['id']):
        nome = q.get('name', '')
        if q.get('side') == 1 or nome.startswith('<') or not 1 <= q.get('level', 0) <= 62:
            continue
        rep = ','.join(f'{a}:{b}' for a, b in q.get('reprewards', []) if b > 0)
        scelta = ','.join(str(x[0]) for x in q.get('itemchoices', []))
        fissi = ','.join(str(x[0]) for x in q.get('itemrewards', []))
        zona = NOMI.get(q.get('category'), 'Altro')
        righe.append('|'.join(str(v) for v in (q['id'], nome.replace('|', '/'), q.get('level'), q.get('reqlevel'),
                                                  q.get('xp') or 0, zona, len(q.get('itemchoices', [])), rep, scelta, fissi)))
    if len(righe) < 500:
        sys.exit(f'Solo {len(righe)} missioni trovate: indice non aggiornato.')
    open(OUT, 'w', encoding='utf-8').write('\n'.join(righe) + '\n')
    print(f'Indice salvato: {len(righe)} missioni.')


if __name__ == '__main__':
    main()
