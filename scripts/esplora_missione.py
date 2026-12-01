"""Stampa la struttura di alcune missioni dalle API di Blizzard (per capire se ci sono le catene)."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import aggiorna as A
from icone import get, API
tok = A.token()
for q in (98069, 1153, 1154, 1201, 6382):
    d = get(f'{API}/data/wow/quest/{q}?namespace=static-forever-eu&locale={A.LOCALE}', tok)
    d.pop('_links', None)
    print(q, json.dumps(d, ensure_ascii=False)[:1500])
