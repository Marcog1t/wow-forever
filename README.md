# Jonny Companion

App companion in italiano per **Jonny Maledetto**, Troll Warlock su WoW Forever EU.

- L'app è in `docs/` ed è pubblicata con GitHub Pages.
- Ogni 2 ore `.github/workflows/aggiorna.yml` scarica i dati del personaggio dalle API di Blizzard
  (`scripts/aggiorna.py`) e aggiorna `docs/dati-jonny.json` solo se c'è qualcosa di nuovo.
- Le chiavi di Blizzard stanno nei segreti del repository: `BLIZZARD_CLIENT_ID` e `BLIZZARD_CLIENT_SECRET`.
- Per aggiornare subito: scheda **Actions** → **Aggiorna i dati di Jonny** → **Run workflow**.
