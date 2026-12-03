#!/usr/bin/env python3
"""Scarica dalle API di Blizzard i dati di Jonny Maledetto e degli amici (WoW Forever).

Jonny va in docs/dati-jonny.json, ogni amico in docs/pg/<slug>.json;
docs/pg/elenco.json elenca tutti i personaggi per il selettore dell'app.

Gira su GitHub Actions. Le chiavi arrivano dai segreti del repository
(BLIZZARD_CLIENT_ID e BLIZZARD_CLIENT_SECRET) e non vengono mai stampate.
Esce senza modificare niente se Blizzard non ha dati nuovi.
"""
import base64, datetime, hashlib, json, os, sys, urllib.error, urllib.parse, urllib.request

REGION = 'eu'
SLUG = os.environ.get('PERSONAGGIO', 'jonny-maledetto')
NAMESPACE = f'profile-forever-{REGION}'
LOCALE = 'en_GB'
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS = os.path.join(ROOT, 'docs')
DATI = os.path.join(ROOT, 'dati')

# Esperienza per passare al livello successivo (tabella di WoW Classic)
XP = {1: 400, 2: 900, 3: 1400, 4: 2100, 5: 2800, 6: 3600, 7: 4500, 8: 5400, 9: 6500, 10: 7600,
      11: 8800, 12: 10100, 13: 11400, 14: 12900, 15: 14400, 16: 16000, 17: 17700, 18: 19400, 19: 21300,
      20: 23200, 21: 25200, 22: 27300, 23: 29400, 24: 31700, 25: 34000, 26: 36400, 27: 38900, 28: 41400,
      29: 44300, 30: 47400, 31: 50800, 32: 54500, 33: 58600, 34: 62800, 35: 67100, 36: 71600, 37: 76100,
      38: 80800, 39: 85700, 40: 90700, 41: 95800, 42: 101000, 43: 106300, 44: 111800, 45: 117500,
      46: 123200, 47: 129100, 48: 135100, 49: 141200, 50: 147500, 51: 153900, 52: 160400, 53: 167100,
      54: 173900, 55: 180800, 56: 187900, 57: 195000, 58: 202300, 59: 209800}

CONSIGLI = {
    'Main Hand': "Debole per un Warlock: prendi un bastone con Intelletto o Stamina (missione o asta).",
    'Legs': "Forza e Spirito servono poco: cerca stoffa con Intelletto o Stamina.",
    'Ring 1': "Agilita' inutile per te: cambiala appena trovi un anello con Intelletto o Stamina.",
}


# Peso delle statistiche per classe (build da livellamento)
PESI = {
    'Warlock': {'INTELLECT': 1.0, 'STAMINA': 1.0, 'SPIRIT': 0.5, 'SPELL_POWER': 1.2},
    'Mage': {'INTELLECT': 1.0, 'STAMINA': 0.8, 'SPIRIT': 0.5, 'SPELL_POWER': 1.2},
    'Druid': {'AGILITY': 1.0, 'STRENGTH': 1.0, 'STAMINA': 0.8, 'INTELLECT': 0.4, 'SPIRIT': 0.2},
    'Warrior': {'STRENGTH': 1.0, 'AGILITY': 0.7, 'STAMINA': 0.9},
    'Shaman': {'STRENGTH': 1.0, 'AGILITY': 0.6, 'INTELLECT': 0.6, 'STAMINA': 0.8, 'SPELL_POWER': 0.6},
    'Paladin': {'STRENGTH': 1.0, 'STAMINA': 0.8, 'INTELLECT': 0.6, 'AGILITY': 0.4, 'SPELL_POWER': 0.5},
}
INCANTATORI = ('Warlock', 'Mage')


def punteggio(stats, spells=None, dps=None, inv='', classe='Warlock'):
    """Valore di un oggetto per la classe: somma pesata delle statistiche, più il DPS dell'arma che conta."""
    peso = PESI.get(classe, PESI['Warlock'])
    p = sum(peso.get((st.get('type') or {}).get('type'), 0) * st.get('value', 0) for st in stats or [])
    import re as _re
    for sp in spells or []:
        m = _re.search(r'magical spells(?: and effects)? by up to (\d+)', sp.get('description', ''))
        if m and 'SPELL_POWER' in peso:
            p += peso['SPELL_POWER'] * int(m.group(1))
    if dps:
        if classe in INCANTATORI:
            if inv in ('RANGED', 'RANGEDRIGHT'):
                p += dps  # per la bacchetta conta anche il DPS
        elif inv not in ('RANGED', 'RANGEDRIGHT', 'THROWN'):
            p += dps * 3  # per chi combatte in mischia l'arma conta molto
    return round(p, 1)


def slug(nome):
    """Slug per le API di Blizzard (come in extra.py)."""
    import unicodedata
    return urllib.parse.quote(unicodedata.normalize('NFC', ' '.join(nome.split()).lower()).replace(' ', '-'))


def nome_file(nome):
    """Nome di file sicuro per il sito: solo lettere senza accenti, cifre e trattini."""
    import re, unicodedata
    s = unicodedata.normalize('NFKD', nome.lower()).encode('ascii', 'ignore').decode()
    return re.sub(r'[^a-z0-9]+', '-', s).strip('-') or 'pg'


def token():
    cid, sec = os.environ.get('BLIZZARD_CLIENT_ID'), os.environ.get('BLIZZARD_CLIENT_SECRET')
    if not cid or not sec:
        sys.exit('Mancano i segreti BLIZZARD_CLIENT_ID e BLIZZARD_CLIENT_SECRET.')
    req = urllib.request.Request('https://oauth.battle.net/token', data=b'grant_type=client_credentials',
                                 headers={'Authorization': 'Basic ' + base64.b64encode(f'{cid}:{sec}'.encode()).decode()})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return json.load(r)['access_token']
    except urllib.error.HTTPError as e:
        sys.exit(f'Accesso a Battle.net non riuscito (HTTP {e.code}): controlla le chiavi nei segreti.')


def get(url, tok):
    req = urllib.request.Request(url, headers={'Authorization': f'Bearer {tok}'})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        print(f'  {url.split("?")[0].split("/character/")[-1]}: HTTP {e.code}')
        return None


def scarica(tok, SLUG, out_path, dati_dir):
    """Scarica un personaggio e scrive il suo file. Ritorna la voce per l'elenco, o None."""
    base = f'https://{REGION}.api.blizzard.com/profile/wow/character/{SLUG}'
    q = f'?namespace={NAMESPACE}&locale={LOCALE}'
    ep = {'profilo': '', 'equip': '/equipment', 'prof': '/professions', 'rep': '/reputations',
          'compl': '/quests/completed', 'corso': '/quests', 'stats': '/statistics', 'talenti': '/specializations', 'media': '/character-media'}
    r = {k: get(base + v + q, tok) for k, v in ep.items()}
    if not r['profilo']:
        print(f'{SLUG}: profilo non disponibile (serve il livello 10 e un logout).')
        return None

    prof, stats = r['profilo'], r['stats'] or {}
    classe = (prof.get('character_class') or {}).get('name') or 'Warlock'
    razza = (prof.get('race') or {}).get('name') or ''
    img = {a['key']: a['value'] for a in (r['media'] or {}).get('assets', [])}
    lv, xp = prof['level'], prof['experience']
    need = XP.get(lv)
    corso = (r['corso'] or {}).get('in_progress', [])

    def eff(k):
        v = stats.get(k)
        return v.get('effective') if isinstance(v, dict) else v

    profilo = {
        'nome': f"{prof['name']} {prof.get('surname', '')}".strip(), 'livello': lv, 'esperienza': xp,
        'classe': classe, 'razza': razza, 'fazione': (prof.get('faction') or {}).get('name'), 'slug': SLUG,
        'avatar': img.get('avatar'), 'figura': img.get('main-raw'),
        'xp_livello': need, 'percentuale': round(xp / need * 100, 1) if need else None,
        'xp_mancante_al_30': ((need - xp) + sum(XP[l] for l in range(lv + 1, 30))) if need and lv < 30 else 0,
        'missioni_completate': len((r['compl'] or {}).get('quests', [])), 'missioni_in_corso': len(corso),
        'salute': stats.get('health'), 'mana': stats.get('power'), 'intelletto': eff('intellect'),
        'stamina': eff('stamina'), 'spirito': eff('spirit'), 'spell_power': stats.get('spell_power'),
        'critico_magie': round((stats.get('spell_crit') or {}).get('value', 0), 1), 'armatura': eff('armor'),
        'forza': eff('strength'), 'agilita': eff('agility'), 'potenza_attacco': stats.get('attack_power'),
        'critico_mischia': round((stats.get('melee_crit') or {}).get('value', 0), 1),
        'schivata': round((stats.get('dodge') or {}).get('value', 0), 1),
    }

    equip = [{'id': it['item']['id'], 'slot': it['slot']['name'], 'tipo': it['slot']['type'], 'inv': (it.get('inventory_type') or {}).get('type'), 'punteggio': punteggio(it.get('stats'), it.get('spells'), it.get('weapon', {}).get('dps', {}).get('value'), it.get('inventory_type', {}).get('type', ''), classe), 'oggetto': it['name'], 'qualita': it['quality']['name'],
              'statistiche': ', '.join(s['display']['display_string'] for s in it.get('stats', [])),
              'dps': it.get('weapon', {}).get('dps', {}).get('value'), 'consiglio': CONSIGLI.get(it['slot']['name'], '') if classe == 'Warlock' else ''}
             for it in (r['equip'] or {}).get('equipped_items', [])]

    profs = [{'professione': x['profession']['name'], 'tipo': 'principale' if g == 'primaries' else 'secondaria',
              'punti': t['skill_points'], 'massimo': t['max_skill_points']}
             for g in ('primaries', 'secondaries') for x in (r['prof'] or {}).get(g, []) for t in x.get('tiers', [])]

    reps = [{'fazione': x['faction']['name'], 'stato': x['standing']['name'], 'valore': x['standing']['value'],
             'massimo': x['standing']['max']} for x in (r['rep'] or {}).get('reputations', [])]

    diario = []
    for x in corso:
        d = get(x['key']['href'] + f'&locale={LOCALE}', tok) or {}
        diario.append({'id': x.get('id'), 'nome': x.get('name'),
                       'zona': (d.get('area') or {}).get('name') or (d.get('category') or {}).get('name'),
                       'livello': (d.get('requirements') or {}).get('min_character_level') or d.get('level'),
                       'xp': (d.get('rewards') or {}).get('experience')})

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
    walk(r['talenti'] or {})

    # Esce senza toccare niente se i dati di gioco non sono cambiati
    sostanza = json.dumps([profilo, equip, profs, reps, diario, tal], sort_keys=True)
    impronta = hashlib.sha256(sostanza.encode()).hexdigest()
    voce = {'slug': SLUG, 'nome': profilo['nome'], 'classe': classe, 'razza': razza, 'livello': lv, 'esperienza': xp,
            'avatar': img.get('avatar'), 'file': os.path.relpath(out_path, DOCS).replace(os.sep, '/')}
    imp_path = os.path.join(dati_dir, 'impronta.txt')
    if os.path.exists(imp_path) and open(imp_path).read().strip() == impronta and os.path.exists(out_path):
        print(f'{SLUG}: nessun dato nuovo da Blizzard.')
        return voce

    ora = datetime.datetime.now(datetime.timezone.utc).astimezone(datetime.timezone(datetime.timedelta(hours=1))).isoformat(timespec='seconds')
    profilo['aggiornato'] = ora
    reg_path = os.path.join(dati_dir, 'registro.json')
    reg = json.load(open(reg_path, encoding='utf-8'))['rows'] if os.path.exists(reg_path) else []
    reg.append({'aggiornato': ora, 'livello': lv, 'esperienza': xp,
                'livello_decimale': round(lv + (xp / need if need else 0), 2),
                'missioni_completate': profilo['missioni_completate']})
    os.makedirs(dati_dir, exist_ok=True)
    json.dump({'rows': reg}, open(reg_path, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    open(imp_path, 'w').write(impronta)

    app = {'diario': diario, 'talenti': tal, 'completate': sorted(q.get('id') for q in (r['compl'] or {}).get('quests', []) if q.get('id')), 'aggiornato': ora, 'profilo': profilo, 'equip': equip,
           'missioni': [], 'professioni': profs, 'registro': reg}
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    json.dump(app, open(out_path, 'w', encoding='utf-8'), ensure_ascii=False)
    print(f'{SLUG}: aggiornato, livello {lv}, {xp} XP, {len(diario)} missioni nel diario.')
    return voce


def main():
    tok = token()
    elenco = []
    v = scarica(tok, SLUG, os.path.join(DOCS, 'dati-jonny.json'), DATI)
    if v:
        elenco.append(v)
    amici_path = os.path.join(DOCS, 'amici.json')
    nomi = json.load(open(amici_path, encoding='utf-8')) if os.path.exists(amici_path) else []
    for nome in nomi:
        s, f = slug(nome), nome_file(nome)
        try:
            v = scarica(tok, s, os.path.join(DOCS, 'pg', f + '.json'), os.path.join(DATI, 'pg', f))
        except Exception as e:  # un amico con dati strani non deve fermare gli altri
            print(f'{s}: errore {type(e).__name__}')
            v = None
        if v:
            v['slug'] = f
        elenco.append(v or {'slug': f, 'nome': nome, 'errore': "Non trovato: serve almeno il livello 10 e un logout dopo l'ultima sessione."})
    os.makedirs(os.path.join(DOCS, 'pg'), exist_ok=True)
    vecchio_path = os.path.join(DOCS, 'pg', 'elenco.json')
    nuovo = json.dumps(elenco, ensure_ascii=False, indent=0)
    if not os.path.exists(vecchio_path) or open(vecchio_path, encoding='utf-8').read() != nuovo:
        open(vecchio_path, 'w', encoding='utf-8').write(nuovo)


if __name__ == '__main__':
    main()
