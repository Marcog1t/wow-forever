#!/usr/bin/env python3
"""Recupera dalle API di Blizzard le immagini ufficiali per l'app e le salva in docs/icone.json.

- immagini del personaggio (avatar e figura intera) dal Profile API;
- icone degli oggetti indossati;
- icone delle magie e dei talenti del Warlock (cercate per nome).

Salva solo gli indirizzi delle immagini: le immagini restano sui server di Blizzard.
Le voci già trovate non vengono richieste di nuovo.
"""
import datetime, json, os, re, sys, urllib.error, urllib.parse, urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import aggiorna as A  # riusa token() e le impostazioni

ROOT = A.ROOT
MASSIMO_RICERCHE = 150  # ricerche per giro, per non far durare troppo il lavoro
OUT = os.path.join(ROOT, 'docs', 'icone.json')
API = f'https://{A.REGION}.api.blizzard.com'
STATICI = ['static-forever-eu', 'static-classic1x-eu', 'static-classic-eu']


# Id delle magie di WoW Classic, usati quando la ricerca per nome non trova niente
ID_CLASSIC = {
    'Bane of Agony': 980, 'Bane of Doom': 603, 'Banish': 710, 'Create Firestone': 6366, 'Create Healthstone': 6201,
    'Create Soulstone': 693, 'Create Spellstone': 2362, 'Curse of Recklessness': 704, 'Curse of Tongues': 1714,
    'Curse of Weakness': 702, 'Curse of the Elements': 1490, 'Death Coil': 6789, 'Demon Armor': 706, 'Demon Skin': 687,
    'Detect Invisibility': 132, 'Drain Life': 689, 'Drain Mana': 5138, 'Drain Soul': 1120, 'Eye of Kilrogg': 126,
    'Fear': 5782, 'Health Funnel': 755, 'Hellfire': 1949, 'Howl of Terror': 5484, 'Immolate': 348,
    'Improved Bane of Agony': 18827, 'Improved Corruption': 17810, 'Improved Drains': 17804, 'Improved Felhunter': 691,
    'Improved Health Funnel': 18703, 'Improved Imp': 18694, 'Improved Life Tap': 18182, 'Improved Sayaad': 18754,
    'Improved Shadow Bolt': 17793, 'Improved Voidwalker': 18705, 'Portal of Summoning': 698, 'Rain of Fire': 5740,
    'Ritual of Summoning': 698, 'Searing Pain': 5676, 'Sense Demons': 5500, 'Shadow Bolt': 686, 'Shadow Ward': 6229,
    'Soul Fire': 6353, 'Subjugate Demon': 1098, 'Unending Breath': 5697,
}


def get(url, tok):
    req = urllib.request.Request(url, headers={'Authorization': f'Bearer {tok}'})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        return {'_errore': e.code}
    except Exception as e:  # rete instabile: riprova al prossimo giro
        return {'_errore': str(e)}


def icona(media):
    for a in (media or {}).get('assets', []):
        if a.get('key') == 'icon':
            return a.get('value')
    return None


def nomi_magie():
    html = open(os.path.join(ROOT, 'docs', 'index.html'), encoding='utf-8').read()
    nomi = set(re.findall(r'^\["\w+","([^"]+)","[^"]+",\d,\d,\d,\d,', html, re.M))       # talenti
    blocco = html[re.search(r'(?:const|let) SPD=\{', html).start():re.search(r'(?:const|let) RAC=', html).start()]
    nomi |= set(re.findall(r'"([^"]+)":\["[AXD]"', blocco))                               # magie
    nomi |= set(re.findall(r'\["(Berserking|Rapid Regeneration|Regeneration|Beast Slaying)"', html))
    # le altre classi del gruppo (docs/classi/*.json)
    cartella = os.path.join(ROOT, 'docs', 'classi')
    for f in sorted(os.listdir(cartella)) if os.path.isdir(cartella) else []:
        if f == 'razze.json':
            nomi |= {x[0] for r in json.load(open(os.path.join(cartella, f), encoding='utf-8')).values() for x in r}
            continue
        c = json.load(open(os.path.join(cartella, f), encoding='utf-8'))
        nomi |= {t[1] for t in c.get('td', [])} | set(c.get('magie', {}))
    return sorted(nomi)


def main():
    tok = A.token()
    dati = json.load(open(OUT, encoding='utf-8')) if os.path.exists(OUT) else {}
    dati.setdefault('personaggio', {}); dati.setdefault('oggetti', {}); dati.setdefault('magie', {})
    q = f'?namespace={A.NAMESPACE}&locale={A.LOCALE}'

    # Personaggio
    cm = get(f'{API}/profile/wow/character/{A.SLUG}/character-media{q}', tok)
    for a in cm.get('assets', []):
        dati['personaggio'][a['key']] = a['value']
    print('Personaggio:', ', '.join(dati['personaggio']) or f"nessuna immagine ({cm.get('_errore')})")

    # Oggetti indossati
    eq = get(f'{API}/profile/wow/character/{A.SLUG}/equipment{q}', tok)
    nuovi = 0
    for it in eq.get('equipped_items', []):
        iid = str(it['item']['id'])
        if iid in dati['oggetti']:
            continue
        href = (it.get('media') or {}).get('key', {}).get('href')
        url = icona(get(href + f'&locale={A.LOCALE}', tok)) if href else None
        if url:
            dati['oggetti'][iid] = url; nuovi += 1
    print(f'Oggetti: {nuovi} icone nuove, {len(dati["oggetti"])} in tutto')

    # Magie e talenti, cercati per nome
    oggi = datetime.date.today()
    prova = dati.setdefault('ultimo_tentativo', {})
    def da_provare(n):  # i nomi non trovati si riprovano solo una volta a settimana
        t = prova.get(n)
        return not t or (oggi - datetime.date.fromisoformat(t)).days >= 7
    mancanti = [n for n in nomi_magie() if n not in dati['magie'] and da_provare(n)][:MASSIMO_RICERCHE]
    trovate, errori = 0, set()
    for nome in mancanti:
        for ns in STATICI:
            ris = []
            for loc in ('en_GB', 'en_US'):
                s = get(f'{API}/data/wow/search/spell?' + urllib.parse.urlencode(
                    {'namespace': ns, f'name.{loc}': nome, 'orderby': 'id', '_pageSize': 50}), tok)
                if '_errore' in s:
                    errori.add(f'{ns}: {s["_errore"]}')
                    continue
                ris = [r['data'] for r in s.get('results', [])
                       if any((v or '').lower() == nome.lower() for v in (r['data'].get('name') or {}).values())]
                if ris:
                    break
            url = None
            for d in ris:
                url = icona(get(f'{API}/data/wow/media/spell/{d["id"]}?namespace={ns}', tok))
                if url:
                    break
            if url:
                dati['magie'][nome] = url; trovate += 1
                prova.pop(nome, None)
                break
        if nome not in dati['magie'] and nome in ID_CLASSIC:
            for ns in STATICI:
                url = icona(get(f'{API}/data/wow/media/spell/{ID_CLASSIC[nome]}?namespace={ns}', tok))
                if url:
                    dati['magie'][nome] = url; trovate += 1
                    break
        if nome not in dati['magie']:
            prova[nome] = oggi.isoformat()
    print(f'Magie: {trovate} trovate su {len(mancanti)} cercate; non trovate: '
          + ', '.join(n for n in mancanti if n not in dati['magie'])[:1500])
    if errori:
        print('Risposte di errore della ricerca:', '; '.join(sorted(errori)))

    json.dump(dati, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, indent=0, sort_keys=True)


if __name__ == '__main__':
    main()
