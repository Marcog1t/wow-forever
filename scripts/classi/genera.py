"""Genera docs/classi/<Classe>.json dai file dei dati di classe e controlla la build consigliata."""
import json, os, importlib.util
QUI = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(QUI, '..', '..', 'docs', 'classi')
CLASSI = {'Druid': ('druido', 'Druido'), 'Warrior': ('guerriero', 'Guerriero'), 'Mage': ('mago', 'Mago'), 'Shaman': ('sciamano', 'Sciamano'), 'Paladin': ('paladino', 'Paladino')}

def carica(n):
    s = importlib.util.spec_from_file_location(n, os.path.join(QUI, n + '.py')); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m

def trainer(t):
    if isinstance(t, dict):
        return {str(k): v for k, v in t.items()}
    out = {}
    for riga in t.strip().splitlines():
        l, nuovi, gradi = riga.split('|')
        out[l] = [nuovi.strip(), gradi.strip()]
    return out

os.makedirs(OUT, exist_ok=True)
for classe, (mod, it) in CLASSI.items():
    m = carica(mod)
    td = [[a[0], a[1], '', a[2], a[3], a[4], a[5], a[6], a[7], a[8]] for a in m.T]
    by = {a[1]: a for a in td}; ids = {a[0]: a for a in td}
    assert len(by) == len(td) and len(ids) == len(td), classe
    for a in td:
        assert a[7] is None or a[7] in ids, (classe, a)
    build = []
    for p in m.BUILD.split(','):
        n, _, k = p.partition('*')
        build += [by[n][0]] * int(k or 1)
    assert len(build) == 51, (classe, len(build))
    # controllo regole: riga sbloccata ogni 5 punti nell'albero, prerequisiti al massimo, gradi
    r = {}
    for i, idt in enumerate(build):
        a = ids[idt]; tree = a[3]
        spesi = sum(v for k, v in r.items() if ids[k][3] == tree)
        assert spesi >= (a[4] - 1) * 5, (classe, 'riga', a[1], 10 + i)
        assert a[7] is None or r.get(a[7], 0) == ids[a[7]][6], (classe, 'prerequisito', a[1])
        r[idt] = r.get(idt, 0) + 1
        assert r[idt] <= a[6], (classe, 'gradi', a[1])
    dati = {'classe': classe, 'nome': it, 'alberi': m.ALBERI, 'td': td, 'build': build,
            'trainer': trainer(m.TRAINER), 'magie': m.MAGIE, 'talmagie': m.TAL_MAGIE, 'hint': {str(k): v for k, v in getattr(m, 'HINT', {}).items()}}
    json.dump(dati, open(os.path.join(OUT, classe + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    print(classe, len(td), 'talenti', len(dati['trainer']), 'livelli', len(m.MAGIE), 'magie')

# Professioni: percorsi di metabot.gg (calcolati sui dati di WoW Forever)
PRO = os.path.join(QUI, '..', 'professioni')
prof = {}
for f in sorted(os.listdir(PRO)):
    if f.endswith('.txt'):
        righe = []
        for r in open(os.path.join(PRO, f), encoding='utf-8').read().strip().splitlines():
            a, b, nome, n, imp, mat = r.split('|')
            livello, _, fonte = imp.partition('~')
            righe.append([int(a), int(b), nome, int(n), livello.rstrip('*'), 'trainer' if fonte.startswith('Trainer') else 'ricetta' if 'Recipe' in fonte else 'automatica',
                          [[x.rsplit('×', 1)[0], int(x.rsplit('×', 1)[1])] for x in mat.split(',')]])
        prof[f[:-4]] = righe
json.dump(prof, open(os.path.join(OUT, 'professioni.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print('Professioni:', ', '.join(f'{k} {len(v)} passi' for k, v in prof.items()))
