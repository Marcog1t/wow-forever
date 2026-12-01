#!/usr/bin/env python3
"""Dati in più per l'app, dalle API di Blizzard:

- docs/oggetti.json: gli oggetti in ricompensa delle missioni nel diario, con il loro valore per un Warlock;
- docs/amici-dati.json: livello e ritratto degli amici elencati in docs/amici.json;
- docs/asta.json: prezzi all'asta di erbe e pozioni, se l'API delle aste risponde per WoW Forever.

Ogni parte è indipendente: se una non funziona, le altre vanno avanti.
"""
import json, os, statistics, sys, time, unicodedata, urllib.parse

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import aggiorna as A
from icone import get, icona, API, STATICI

DOCS = os.path.join(A.ROOT, 'docs')
USABILI = {'Cloth', 'Miscellaneous', 'Staff', 'Dagger', 'Sword', 'Wand'}
SLOT = {'HEAD': ['HEAD'], 'NECK': ['NECK'], 'SHOULDER': ['SHOULDER'], 'CLOAK': ['BACK'], 'CHEST': ['CHEST'],
        'ROBE': ['CHEST'], 'WRIST': ['WRIST'], 'HAND': ['HANDS'], 'WAIST': ['WAIST'], 'LEGS': ['LEGS'],
        'FEET': ['FEET'], 'FINGER': ['FINGER_1', 'FINGER_2'], 'TRINKET': ['TRINKET_1', 'TRINKET_2'],
        'WEAPON': ['MAIN_HAND'], 'TWOHWEAPON': ['MAIN_HAND'], 'WEAPONMAINHAND': ['MAIN_HAND'],
        'HOLDABLE': ['OFF_HAND'], 'WEAPONOFFHAND': ['OFF_HAND'], 'SHIELD': ['OFF_HAND'],
        'RANGED': ['RANGED'], 'RANGEDRIGHT': ['RANGED']}
ERBE_POZIONI = {2447: 'Peacebloom', 765: 'Silverleaf', 2449: 'Earthroot', 785: 'Mageroyal', 2450: 'Briarthorn',
                3820: 'Stranglekelp', 2453: 'Bruiseweed', 3355: 'Wild Steelbloom', 3356: 'Kingsblood',
                3357: 'Liferoot', 3369: 'Grave Moss', 3818: 'Fadeleaf', 3821: 'Goldthorn', 3358: "Khadgar's Whisker",
                2458: 'Elixir of Minor Fortitude', 3383: 'Elixir of Wisdom', 3385: 'Lesser Mana Potion',
                3827: 'Mana Potion', 858: 'Lesser Healing Potion', 929: 'Healing Potion'}


def carica(nome, vuoto):
    p = os.path.join(DOCS, nome)
    return json.load(open(p, encoding='utf-8')) if os.path.exists(p) else vuoto


def salva(nome, dati):
    json.dump(dati, open(os.path.join(DOCS, nome), 'w', encoding='utf-8'), ensure_ascii=False, sort_keys=True)


MAX_OGGETTI = 400  # oggetti nuovi per giro
MAX_MISSIONI = 300  # missioni di cui chiedere le ricompense per giro


def xp_missione(L):
    """Esperienza tipica di una missione del livello L (ricavata dall'archivio con i livelli)."""
    return max(80, 100 * L - 450) if L <= 30 else 2450 + (L - 30) * 65 if L < 40 else 3150 + (L - 40) * 150


def zone_app():
    """Zone e codici zona come nell'app: {nome: (min, max, fazione)}, {codice: nome}."""
    import re
    html = open(os.path.join(DOCS, 'index.html'), encoding='utf-8').read()
    zl = json.loads(re.search(r'const ZONE=(\[.*?\]);', html).group(1))
    zc = json.loads(re.sub(r'(\d+):', r'"\1":', re.search(r'const ZC=(\{.*?\});', html).group(1)))
    return {z[0]: (z[1], z[2], z[3]) for z in zl}, zc


def stima_livello(p, zone):
    """Livello di una riga dell'indice: quello vero se c'è, altrimenti stimato da esperienza e zona."""
    zr, zc = zone
    if p[2] not in ('', '0'):
        return int(p[2])
    nome = zc.get(p[5], p[5]) if len(p) > 5 else ''
    z = zr.get(nome)
    if not z or z[2] == 'A':
        return None  # città e zone sconosciute: livello non stimabile
    x = int(p[4] or 0) if len(p) > 4 else 0
    l = min(range(1, 63), key=lambda L: abs(xp_missione(L) - x)) if x else None
    if z:
        return round((z[0] + z[1]) / 2) if l is None else min(max(l, z[0]), z[1])
    return l


def oggetti(tok):
    import glob
    app = carica('dati-jonny.json', {})
    livelli = {(app.get('profilo') or {}).get('livello') or 1}
    zone = zone_app()
    app['diario'] = list(app.get('diario', []))
    for f in glob.glob(os.path.join(DOCS, 'pg', '*.json')):  # anche le missioni degli amici
        if not f.endswith('elenco.json'):
            dd = json.load(open(f, encoding='utf-8'))
            app['diario'] += dd.get('diario', [])
            livelli.add((dd.get('profilo') or {}).get('livello') or 1)
    righe = open(os.path.join(DOCS, 'indice-missioni.txt'), encoding='utf-8').read().splitlines()
    premi = {}
    for r in righe:
        p = r.split('|')
        if len(p) >= 10:
            premi[int(p[0])] = [int(x) for x in (p[8] + ',' + p[9]).split(',') if x]
    cache = carica('oggetti.json', {})
    mappa = cache.setdefault('_premi', {})
    for q in app.get('diario', []):  # ricompense delle missioni nel diario, dalle API di Blizzard
        qid = str(q.get('id'))
        if qid in mappa:
            continue
        m = get(f'{API}/data/wow/quest/{qid}?namespace=static-forever-eu&locale={A.LOCALE}', tok)
        it = (m.get('rewards') or {}).get('items') or {}
        mappa[qid] = {'scelta': [(i.get('item') or {}).get('id') for i in it.get('choice_of', [])],
                      'fissi': [(i.get('item') or {}).get('id') for i in it.get('items', [])]}
    # ricompense delle missioni vicine al livello di ogni personaggio che l'indice non ha
    vicine = []
    for r in righe:
        p = r.split('|')
        e = stima_livello(p, zone)
        if e is not None and any(L - 2 <= e <= L + 5 for L in livelli):
            q = int(p[0])
            if q not in premi and str(q) not in mappa:
                vicine.append(q)
    for q in vicine[:MAX_MISSIONI]:
        m = get(f'{API}/data/wow/quest/{q}?namespace=static-forever-eu&locale={A.LOCALE}', tok)
        if '_errore' in m:
            mappa[str(q)] = {'scelta': [], 'fissi': []}
            continue
        it = (m.get('rewards') or {}).get('items') or {}
        mappa[str(q)] = {'scelta': [(i.get('item') or {}).get('id') for i in it.get('choice_of', [])],
                         'fissi': [(i.get('item') or {}).get('id') for i in it.get('items', [])]}
    print(f'Ricompense chieste a Blizzard per {min(len(vicine), MAX_MISSIONI)} missioni vicine al livello.')
    for qid, v in mappa.items():
        premi[int(qid)] = [i for i in v['scelta'] + v['fissi'] if i]
    servono = {i for q in app.get('diario', []) for i in premi.get(q.get('id'), [])}
    # anche le ricompense delle missioni vicine al livello di ogni personaggio (per gli upgrade)
    for L in livelli:
        for r in righe:
            p = r.split('|')
            e = stima_livello(p, zone)
            if e is not None and L - 2 <= e <= L + 5:
                servono |= set(premi.get(int(p[0]), []))
    servono = sorted(servono, key=lambda i: str(i) in cache)[:MAX_OGGETTI + len(cache)]
    nuovi = 0
    for iid in servono:
        if nuovi >= MAX_OGGETTI:
            break
        if str(iid) in cache and 'stat' in cache[str(iid)]:
            continue
        ns = STATICI[0]
        d = None
        for ns in STATICI:
            d = get(f'{API}/data/wow/item/{iid}?namespace={ns}&locale={A.LOCALE}', tok)
            if '_errore' not in d:
                break
        if not d or '_errore' in d:
            continue
        pi = d.get('preview_item', {})
        inv = (d.get('inventory_type') or {}).get('type', '')
        sub = (d.get('item_subclass') or {}).get('name', '')
        med = get(f"{API}/data/wow/media/item/{iid}?namespace={ns}", tok)
        cache[str(iid)] = {'nome': d.get('name'), 'qualita': (d.get('quality') or {}).get('name'), 'tipo': inv,
                           'sottoclasse': sub, 'usabile': sub in USABILI or inv in ('NECK', 'FINGER', 'TRINKET', 'CLOAK'),
                           'slot': SLOT.get(inv, []), 'icona': icona(med),
                           'statistiche': ', '.join(s.get('display', {}).get('display_string', '') for s in pi.get('stats', [])),
                           'punteggio': A.punteggio(pi.get('stats'), pi.get('spells'), (pi.get('weapon') or {}).get('dps', {}).get('value'), inv),
                           # dati grezzi: l'app calcola valore e uso per la classe del personaggio scelto
                           'stat': {(st.get('type') or {}).get('type'): st.get('value', 0) for st in pi.get('stats', []) if st.get('type')},
                           'sp': sum(int(m) for sp in pi.get('spells', []) for m in __import__('re').findall(r'magical spells(?: and effects)? by up to (\d+)', sp.get('description', ''))),
                           'dps': (pi.get('weapon') or {}).get('dps', {}).get('value'),
                           'livello_richiesto': ((pi.get('requirements') or {}).get('level') or {}).get('value')}
        nuovi += 1
    salva('oggetti.json', cache)
    print(f'Oggetti in ricompensa: {nuovi} nuovi, {len(cache)} in archivio')


def slug(nome):
    s = unicodedata.normalize('NFC', nome.strip().lower()).replace(' ', '-')
    return urllib.parse.quote(s)


def amici(tok):
    nomi = carica('amici.json', [])
    ico = carica('icone.json', {})
    ico.setdefault('oggetti', {})
    out = []
    for nome in nomi:
        q = f'?namespace={A.NAMESPACE}&locale={A.LOCALE}'
        base = f'{API}/profile/wow/character/{slug(nome)}'
        p = get(base + q, tok)
        if '_errore' in p:
            out.append({'nome': nome, 'errore': "Non trovato: serve almeno il livello 10 e un logout dopo l'ultima sessione."})
            continue
        m = get(base + '/character-media' + q, tok)
        img = {a['key']: a['value'] for a in m.get('assets', [])}
        lv, xp = p.get('level'), p.get('experience', 0)
        st = get(base + '/statistics' + q, tok)
        eff = lambda k: (st.get(k) or {}).get('effective') if isinstance(st.get(k), dict) else st.get(k)
        eq = get(base + '/equipment' + q, tok)
        equip = []
        for it in eq.get('equipped_items', []):
            iid = str(it['item']['id'])
            if iid not in ico['oggetti']:
                href = (it.get('media') or {}).get('key', {}).get('href')
                url = icona(get(href + f'&locale={A.LOCALE}', tok)) if href else None
                if url:
                    ico['oggetti'][iid] = url
            equip.append({'id': it['item']['id'], 'slot': it['slot']['name'], 'oggetto': it['name'],
                          'qualita': it['quality']['name'],
                          'statistiche': ', '.join(s['display']['display_string'] for s in it.get('stats', []))})
        pr = get(base + '/professions' + q, tok)
        profs = [{'professione': x['profession']['name'], 'punti': t['skill_points'], 'massimo': t['max_skill_points']}
                 for g in ('primaries', 'secondaries') for x in pr.get(g, []) for t in x.get('tiers', [])]
        tal = []
        def walk(o, attivo=True):
            if isinstance(o, dict):
                if 'is_active' in o:
                    attivo = bool(o['is_active'])
                if 'talent_rank' in o and attivo:
                    n = ((o.get('spell_tooltip') or {}).get('spell') or {}).get('name') or (o.get('talent') or {}).get('name')
                    if n:
                        tal.append({'nome': n, 'grado': o['talent_rank']})
                for v in o.values():
                    walk(v, attivo)
            elif isinstance(o, list):
                for v in o:
                    walk(v, attivo)
        walk(get(base + '/specializations' + q, tok))
        out.append({'nome': f"{p.get('name', nome)} {p.get('surname', '')}".strip(), 'livello': lv, 'esperienza': xp,
                    'xp_livello': A.XP.get(lv), 'classe': (p.get('character_class') or {}).get('name'),
                    'razza': (p.get('race') or {}).get('name'), 'avatar': img.get('avatar'), 'figura': img.get('main-raw'),
                    'statistiche': {'salute': st.get('health'), 'mana': st.get('power'), 'forza': eff('strength'),
                                    'agilita': eff('agility'), 'intelletto': eff('intellect'), 'stamina': eff('stamina'),
                                    'spirito': eff('spirit'), 'armatura': eff('armor')},
                    'equip': equip, 'professioni': profs, 'talenti': tal})
    salva('amici-dati.json', out)
    salva('icone.json', ico)
    print(f'Amici: {len(out)}')


def asta(tok):
    idx = None
    for ns in ('dynamic-forever-eu',):  # solo WoW Forever: i reami di Classic non c'entrano
        idx = get(f'{API}/data/wow/connected-realm/index?namespace={ns}', tok)
        print(f'Indice reami ({ns}):', 'ok' if '_errore' not in idx else idx['_errore'])
        if '_errore' not in idx:
            break
    if not idx or '_errore' in idx or not idx.get('connected_realms'):
        return
    href = idx['connected_realms'][0]['href']
    base = href.split('?')[0]
    ah = get(f'{base}/auctions/index?namespace={ns}', tok)
    if '_errore' in ah:
        print('Case d\'asta:', ah['_errore']); return
    prezzi = {}
    for casa in ah.get('auctions', [])[:3]:
        d = get(casa['key']['href'], tok)
        for a in d.get('auctions', []):
            iid = (a.get('item') or {}).get('id')
            if iid in ERBE_POZIONI and a.get('buyout'):
                prezzi.setdefault(iid, []).append(a['buyout'] / max(1, a.get('quantity', 1)))
        print(f"Casa {casa.get('name')}: {len(d.get('auctions', []))} aste")
    out = {ERBE_POZIONI[i]: {'id': i, 'minimo': round(min(v)), 'mediana': round(statistics.median(v)), 'offerte': len(v)}
           for i, v in prezzi.items()}
    if out:
        salva('asta.json', {'aggiornato': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), 'prezzi': out})
    print(f'Prezzi trovati: {len(out)}')


def main():
    tok = A.token()
    for parte in (oggetti, amici, asta):
        try:
            parte(tok)
        except Exception as e:
            print(f'{parte.__name__}: errore {e}')


if __name__ == '__main__':
    main()
