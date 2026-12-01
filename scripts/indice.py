#!/usr/bin/env python3
"""Completa docs/indice-missioni.txt con le missioni di tutte le zone, usando le API ufficiali di Blizzard.

Le righe già presenti restano come sono. Per ogni zona dell'Orda o contesa chiede a Blizzard l'elenco
delle missioni e aggiunge quelle che mancano, con nome, zona, esperienza e reputazione.
Le missioni riservate all'Alleanza vengono escluse.

Formato di ogni riga: id|nome|livello|richiesto|xp|zona|n_oggetti_a_scelta|reputazioni|id_a_scelta|id_fissi
"""
import json, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import aggiorna as A
from icone import get, API

OUT = os.path.join(A.ROOT, 'docs', 'indice-missioni.txt')
NS = 'static-forever-eu'
ZONE = {'Durotar', 'Mulgore', 'The Barrens', 'Stonetalon Mountains', 'Ashenvale', 'Thousand Needles', 'Desolace',
        'Dustwallow Marsh', 'Feralas', 'Tanaris', 'Azshara', 'Felwood', "Un'Goro Crater", 'Silithus', 'Winterspring',
        'Orgrimmar', 'Thunder Bluff', 'Moonglade', 'Mount Hyjal', 'Tirisfal Glades', 'Silverpine Forest',
        'Hillsbrad Foothills', 'Alterac Mountains', 'Arathi Highlands', 'Stranglethorn Vale', 'Badlands',
        'Swamp of Sorrows', 'The Hinterlands', 'Searing Gorge', 'Blasted Lands', 'Burning Steppes',
        'Western Plaguelands', 'Eastern Plaguelands', 'Undercity', 'Riverglades',
        'Deadwind Pass', 'Zephras Isle'}  # Duskwood e Wetlands escluse: sono zone dell'Alleanza


def main():
    tok = A.token()
    righe = open(OUT, encoding='utf-8').read().splitlines() if os.path.exists(OUT) else []
    noti = {int(r.split('|')[0]) for r in righe if r}
    print(f'Missioni già in archivio: {len(noti)}')

    idx = get(f'{API}/data/wow/quest/area/index?namespace={NS}&locale={A.LOCALE}', tok)
    if '_errore' in idx:
        sys.exit(f'Elenco delle aree non disponibile: {idx["_errore"]}')
    aree = [a for a in idx.get('areas', []) if a.get('name') in ZONE]
    print(f'Aree: {len(idx.get("areas", []))} in tutto, {len(aree)} utili')

    nuove, campione = [], False
    for a in aree:
        d = get(f'{API}/data/wow/quest/area/{a["id"]}?namespace={NS}&locale={A.LOCALE}', tok)
        lista = d.get('quests', [])
        mancanti = [q for q in lista if q.get('id') not in noti]
        print(f'{a["name"]}: {len(lista)} missioni, {len(mancanti)} da aggiungere', flush=True)
        for q in mancanti:
            m = get(f'{API}/data/wow/quest/{q["id"]}?namespace={NS}&locale={A.LOCALE}', tok)
            if '_errore' in m:
                continue
            if not campione:
                print('Esempio di risposta:', json.dumps({k: v for k, v in m.items() if k != '_links'})[:1200])
                campione = True
            req = m.get('requirements') or {}
            fazione = ((req.get('faction') or {}).get('type') or '').upper()
            if fazione == 'ALLIANCE':
                continue
            nome = (m.get('title') or m.get('name') or q.get('name') or '').replace('|', '/')
            if not nome or nome.startswith('<'):
                continue
            rew = m.get('rewards') or {}
            rep = ','.join(f"{(r.get('reward') or {}).get('id')}:{r.get('value')}" for r in rew.get('reputations', [])
                           if (r.get('value') or 0) > 0)
            scelta = ','.join(str((i.get('item') or {}).get('id')) for i in (rew.get('items') or {}).get('choice_of', []))
            fissi = ','.join(str((i.get('item') or {}).get('id')) for i in (rew.get('items') or {}).get('items', []))
            livello = req.get('min_character_level') or m.get('level') or 0
            nuove.append('|'.join(str(v) for v in (m.get('id', q['id']), nome, livello, req.get('min_character_level') or 0,
                                                     rew.get('experience') or 0, a['name'], len(scelta.split(',')) if scelta else 0,
                                                     rep, scelta, fissi)))
            noti.add(q['id'])
    if not nuove:
        print('Nessuna missione nuova.')
        return
    righe = sorted(righe + nuove, key=lambda r: int(r.split('|')[0]))
    open(OUT, 'w', encoding='utf-8').write('\n'.join(righe) + '\n')
    print(f'Aggiunte {len(nuove)} missioni: archivio di {len(righe)}.')


if __name__ == '__main__':
    main()
