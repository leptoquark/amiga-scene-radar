# Amiga Scene Radar

Dashboard statica responsive per news Amiga, con focus su demoscene e sviluppo. Filtri, timeline mensile, punteggio euristico, preferenze e preferiti locali.

## Pubblicazione su GitHub

1. Crea un repository GitHub, ad esempio `amiga-scene-radar`.
2. Carica **tutti i file**, inclusa `.github/workflows/news.yml`.
3. In **Settings → Pages**, scegli **Deploy from a branch**, branch `main`, cartella `/ (root)`.
4. In **Actions → Aggiorna news Amiga → Run workflow**, esegui la prima raccolta.
5. Verifica in **Settings → Actions → General → Workflow permissions** che le azioni possano scrivere nel repository, se il commit fallisce.
6. Apri il link GitHub Pages fornito dalle impostazioni.

L'aggiornamento è programmato ogni 6 ore. Se una fonte non risponde, le altre continuano; se tutte falliscono, rimane l'archivio precedente. I feed possono cambiare URL o formato: modifica `FEEDS` in `update_news.py` quando necessario. I risultati non sono garantiti finché non si esegue il workflow.

## Avvio locale

```bash
python update_news.py
python -m http.server 8000
```

Apri `http://localhost:8000`. La raccolta richiede accesso a Internet. Nessuna dipendenza Python esterna.

## Privacy e valutazioni

Preferiti e interessi sono salvati solo nel localStorage del browser. Nessun account e nessun tracciamento. I punteggi sono stime automatiche, non voti della community. I link rimandano alle fonti originali.
