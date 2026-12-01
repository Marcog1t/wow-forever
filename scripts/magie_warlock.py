#!/usr/bin/env python3
"""Scarica da Blizzard (WoW Forever) i testi delle magie di danno del Warlock, grado per grado,
e li salva in docs/magie-warlock.json per la stima dei danni nell'app.

Usa gli id delle magie di WoW Classic e controlla che il nome corrisponda; se non corrisponde
cerca la magia per nome. Gira al massimo una volta a settimana.
"""
import datetime, json, os, sys, urllib.parse

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import aggiorna as A
from icone import get, API

OUT = os.path.join(A.ROOT, 'docs', 'magie-warlock.json')
NS = ['static-forever-eu', 'static-classic1x-eu']
GRADI = {
    'Shadow Bolt': [686, 695, 705, 1088, 1106, 7641, 11659, 11660, 11661, 25307],
    'Immolate': [348, 707, 1094, 2941, 11665, 11667, 11668, 25309],
    'Corruption': [172, 6222, 6223, 7648, 11671, 11672, 25311],
    'Bane of Agony': [980, 1014, 6217, 11711, 11712, 11713],
    'Searing Pain': [5676, 17919, 17920, 17921, 17922, 17923],
    'Siphon Life': [18265, 18879, 18880, 18881],
    'Shadowburn': [17877, 18867, 18868, 18869, 18870, 18871],
    'Conflagrate': [17962, 18930, 18931, 18932],
    'Drain Life': [689, 699, 709, 7651, 11699, 11700],
    'Life Tap': [1454, 1455, 1456, 11687, 11688, 11689],
    'Incinerate': [],
    'Wrack': [],
}
VECCHI = {'Bane of Agony': 'Curse of Agony'}


def main():
    if os.path.exists(OUT):
        d = json.load(open(OUT, encoding='utf-8'))
        quando = datetime.date.fromisoformat(d.get('scaricato', '2000-01-01'))
        if (datetime.date.today() - quando).days < 7 and not os.environ.get('FORZA'):
            print('Magie del Warlock già aggiornate questa settimana.')
            return
    tok = A.token()
    out = {'scaricato': datetime.date.today().isoformat(), 'magie': {}}
    for nome, ids in GRADI.items():
        gradi = []
        for i in ids:
            for ns in NS:
                m = get(f'{API}/data/wow/spell/{i}?namespace={ns}&locale={A.LOCALE}', tok)
                if '_errore' not in m:
                    gradi.append({'id': i, 'ns': ns, 'nome': m.get('name'), 'testo': m.get('description')})
                    break
            else:
                gradi.append({'id': i, 'errore': True})
        # ricerca per nome, per controllo e per le magie nuove di Forever
        trovate = []
        for n in {nome, VECCHI.get(nome, nome)}:
            s = get(f'{API}/data/wow/search/spell?' + urllib.parse.urlencode(
                {'namespace': NS[0], 'name.en_GB': n, 'orderby': 'id', '_pageSize': 100}), tok)
            for r in s.get('results', []):
                dd = r.get('data', {})
                if any((v or '').lower() == n.lower() for v in (dd.get('name') or {}).values()):
                    trovate.append(dd.get('id'))
        cand = []
        for i in sorted(set(trovate))[:40]:
            m = get(f'{API}/data/wow/spell/{i}?namespace={NS[0]}&locale={A.LOCALE}', tok)
            if '_errore' not in m:
                cand.append({'id': i, 'nome': m.get('name'), 'testo': m.get('description')})
        out['magie'][nome] = {'gradi': gradi, 'ricerca': cand}
        print(nome, len([g for g in gradi if not g.get('errore')]), 'gradi,', len(cand), 'dalla ricerca')
    json.dump(out, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)


if __name__ == '__main__':
    main()
