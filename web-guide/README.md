# Guida web Nexus

Guida locale ai comandi Jentastic/Nexus, ricavata da
[`docs/nexus-commands.md`](../docs/nexus-commands.md).

## Avvio

Apri `index.html` nel browser. Il file contiene stili, codice e reference:
la consultazione funziona anche senza rete.

| Sistema | Avvio                 |
| ------- | --------------------- |
| macOS   | `avvia_macos.command` |
| Windows | `avvia_windows.bat`   |
| Linux   | `sh avvia_linux.sh`   |

Per consultarla dal telefono sulla stessa Wi-Fi, avvia sul computer:

```sh
python3 serve.py --lan
```

Su Windows puoi usare `py -3 serve.py --lan`. Apri sul telefono l'indirizzo
del computer indicato nel terminale e lascia il server in esecuzione.
Senza `--lan` il server risponde soltanto sul computer locale. Per cambiare
porta usa `--port 8766`; per chiuderlo premi Ctrl+C. Il server richiede Python 3,
senza pacchetti aggiuntivi.

## Comandi

Apri una categoria o cerca il nome di un comando. Le schede riportano sintassi,
esempi, requisiti hardware e indicazioni sul salvataggio delle impostazioni.
Nei diagrammi puoi selezionare i riquadri collegati alle categorie.

Scegli il destinatario, completa i parametri e copia il comando nell'app
Meshtastic. Il prefisso locale indica il nodo su cui eseguire il comando:
azioni come TEXT e TRACE possono comunque trasmettere in radio.

Le spiegazioni sono in italiano. Le tabelle originali restano disponibili in
inglese all'interno della guida. I link a GitHub richiedono una connessione.

## Sviluppo

Per ricompilare serve Python 3.9 o successivo. Node viene usato soltanto
per i test JavaScript.

Il codice della pagina si trova in `src/`; i testi italiani e le sequenze in
`content.py`. `reference.json` identifica la revisione del documento usata
per il catalogo. La compilazione controlla l'hash della reference prima di
generare la pagina.

```sh
python3 build.py
python3 -m unittest discover -s tests
node --test tests/command.test.js
python3 package.py
```

Lo ZIP viene scritto in `dist/` e include sorgenti e reference, per poter
ricompilare la guida anche fuori dal repository. Contiene una sola pagina HTML.

Prima di un commit esegui `trunk fmt web-guide` dalla radice del repository.
I nomi dei comandi e la reference provengono dal progetto Jentastic/Nexus;
le licenze e le attribuzioni del repository restano applicabili ai rispettivi
componenti.
