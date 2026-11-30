"""Testi italiani e sequenze di comandi."""

DESCRIPTIONS = """
HELP|Apre l'indice paginato di aiuto oppure l'aiuto di un argomento specifico.
INFO|Mostra ID, nome breve, versione del firmware, ruolo e MAC del nodo che esegue il comando.
COMPILATION|Mostra piattaforma, architettura, repository e opzioni abilitate durante la compilazione.
VERSION|Restituisce la stringa completa della versione firmware.
DROP|Attiva un filtro in ingresso per il tipo di pacchetto indicato dal tag. Il filtro può impedire consegna ai moduli e ritrasmissione.
UNDROP|Disattiva un filtro in ingresso precedentemente attivato con DROP.
OUTDROP|Attiva un filtro sulle trasmissioni in uscita per NodeInfo, posizione, telemetria, traceroute, admin o routing.
UNOUTDROP|Disattiva il filtro in uscita per il tag specificato.
DROPS|Elenca i filtri in ingresso attivi e le liste di canali privati. Per una maschera completa usa HEXDROPS.
OUTDROPS|Elenca i tag dei filtri in uscita attualmente attivi.
HEXDROPS|Legge la maschera a 64 bit dei filtri in ingresso in formato esadecimale.
HEXOUTDROPS|Legge la maschera a 64 bit dei filtri in uscita in formato esadecimale.
SETHEX|Sostituisce l'intera configurazione dei filtri in ingresso usando una maschera esadecimale a 64 bit.
SETHEXOUT|Sostituisce l'intera configurazione dei filtri in uscita usando una maschera esadecimale a 64 bit.
FIREWALL|Mostra un rapporto paginato con stato dei filtri RX/TX, maschere, validazioni e liste di canali privati.
PRWHITELIST|Gestisce gli hash dei canali privati opachi consentiti. Una lista non vuota rende il filtro dei canali opachi una whitelist.
PRBLACKLIST|Gestisce gli hash dei canali privati opachi da bloccare.
INVALID|Mostra o abilita regole di validazione su posizioni e NodeInfo. UNINVALID disabilita una regola.
RDROP|Blocca pacchetti che arrivano attraverso uno specifico byte identificativo di relay.
RUNDROP|Rimuove un byte relay dalla maschera RDROP.
IDR|Gestisce i relay da ignorare nel meccanismo di soppressione dei duplicati, utile per mitigare ritrasmettitori non coordinati.
UNIDR|Rimuove un relay dalla maschera IDR.
FAV|Contrassegna come preferito un nodo già presente nel NodeDB.
UNFAV|Rimuove il contrassegno di preferito da un nodo del NodeDB.
FFAV|Forza l'aggiunta ai preferiti anche se il nodo non è ancora nel database.
FUNFAV|Forza la rimozione del preferito; se manca, crea il record del nodo.
FAVS|Elenca i nodi preferiti con i rispettivi nomi brevi.
IGNORE|Aggiunge un nodo presente nel NodeDB alla lista ignorati upstream.
UNIGNORE|Rimuove un nodo dalla lista ignorati upstream.
FIGNORE|Forza l'inserimento di un ID nella lista ignorati anche se il nodo non è noto.
FUNIGNORE|Forza la rimozione di un ID dalla lista ignorati.
IGNORED|Elenca i nodi presenti nella lista ignorati upstream.
NIGN|Gestisce la lista ignorati aggiuntiva di Nexus, distinta dalla lista del NodeDB upstream.
DELNODE|Elimina il record di un nodo dal database.
FSIG|Configura fino a 8 pattern binari nel payload da bloccare. Ogni pattern può contenere fino a 16 byte.
ZH|Gestisce il routing zero-hop Nexus con maschera manuale e liste automatiche dei router e CLIENT_BASE sentiti direttamente.
SECURITY|Configura chi può impartire comandi Nexus, le firme richieste, i DM autorizzati, il comportamento dei rifiuti e la protezione replay.
FEATURES|Gestisce la maschera delle funzioni runtime: inoltro al telefono, tunnel raw e comportamento AGC o CLIENT_BASE.
HOPMASK|Imposta hop_start e hop_limit dei pacchetti ritrasmessi a livello globale, oppure disabilita l'override.
CH-HOPMASK|Applica un override degli hop a un singolo canale.
PORT-HOPMASK|Applica un override degli hop a un tipo applicativo, per esempio testo, posizione o telemetria.
HOPSCALE|Legge lo stato del ridimensionamento dinamico degli hop e le preferenze per tipo di pacchetto.
HOPSTATS|Mostra la distribuzione degli hop utilizzati dai pacchetti ricevuti.
HOPMATRIX|Mostra una matrice tra hop iniziali e hop effettivamente usati per osservare la rete.
LORA|Riassume preset, SF, banda, coding rate, frequenza, potenza e ritrasmissione.
LORA-STATUS|Legge i parametri effettivi dell'hardware radio, inclusa la modulazione realmente attiva.
SETLORA|Imposta direttamente SF, banda, coding rate e frequenza. La modifica viene applicata dopo la risposta.
SETFSK|Passa dal modem LoRa a FSK/GFSK sui chip supportati, oppure ritorna a LoRa con OFF.
SETFLRC|Attiva FLRC sui chip SX128x o LR2021, con bitrate, coding rate e parametri opzionali.
PRESET|Carica uno dei preset LoRa standard o aggiuntivi, con protezioni rispetto alle bande supportate dalla radio.
SETPREAMBLE|Legge o imposta la lunghezza del preambolo LoRa, da 6 a 1024 simboli.
SETSYNCWORD|Legge o modifica la syncword radio. RESET ripristina il valore predefinito 0x2B.
SETPOWER|Imposta la potenza di trasmissione richiesta in dBm.
GETTXPOWER|Legge la potenza di trasmissione configurata e quella attiva sul chip.
LNA|Legge la modalità di guadagno dell'amplificatore a basso rumore sui dispositivi supportati.
SETLNA|Modifica la modalità di guadagno LNA sui dispositivi supportati.
TX|Abilita o disabilita le emissioni RF del trasmettitore.
SETREBROADCAST|Sceglie quali pacchetti possono essere ritrasmessi: tutti, locali, noti, nessuno o solo core.
IGNORMQTT|Configura l'esclusione dei pacchetti ricevuti attraverso MQTT.
CLIENTALWAYS|Disabilita la cancellazione della ritrasmissione su CLIENT e CLIENT_BASE, per nodi che devono ripetere come infrastruttura.
BASETEXTS|Applica il comportamento di ritrasmissione forzata ai soli messaggi di testo.
ROLE|Legge il ruolo operativo del dispositivo.
SETROLE|Cambia il ruolo del dispositivo. L'opzione RAM applica il ruolo in memoria senza salvataggio né riavvio.
VOLT|Configura fino a 4 soglie di tensione con azioni di comando, ibernazione o risveglio.
LR2021_SF|Configura direttamente i detector multi-SF del chip LR2021, con syncword opzionali per ogni SF.
JENCORE|Gestisce il percorso MeshCore: companion, relay, identità, contatti, canali JC:, regioni, advert, ping e trace.
JRNODE|Gestisce il motore RNode per Reticulum, in modalità condivisa BRIDGE oppure dedicata STANDALONE.
G3|Controlla il frontend PA/LNA della Station G3 secondo le opzioni supportate dalla scheda.
APC|Gestisce il controllo automatico della potenza, che può ridurre la potenza dei collegamenti diretti secondo il margine SNR.
SPLIT|Affianca al preset principale un preset alternativo per collegare la mesh esterna ai nodi interni, oppure usare la modalità MSF.
TIER|Configura detector con diversi SF, protocolli e syncword sulla stessa frequenza nei target LR2021.
NAME|Cambia il nome lungo del dispositivo e assegna anche un nuovo numero nodo.
OWNER|Imposta insieme nome breve e nome lungo, in quest'ordine, assegnando anche un nuovo numero nodo.
HW|Identifica scheda, famiglia MCU, chip radio e tipo di clock XTAL o TCXO.
ACC|Mostra l'ultimo campione dell'accelerometro sugli assi X, Y e Z, espresso in g.
NODES|Elenca il NodeDB, con filtro di ricerca facoltativo e risposte paginate.
FNODE|Mostra un rapporto dettagliato di uno o più nodi: nomi, hardware, segnale, hop e altre informazioni disponibili.
NODEDB|Consulta il record di un nodo specifico per ID o nome breve.
NODES28|Elenca i nodi identificati come compatibili con le strutture Meshtastic 2.8 o con firme XEdDSA.
DBINFO|Riassume salute e occupazione del NodeDB, nodi online, diretti e preferiti.
FIXMYINFO|Ripara in sede il record del proprio nodo e lo salva, senza inviare un annuncio radio.
ADMINS|Elenca i nodi contrassegnati come amministratori.
NEIGHBORS|Elenca i nodi sentiti direttamente, a zero hop, con il rispettivo SNR.
PHONE|Mostra lo stato dei collegamenti locali Bluetooth, seriale e Wi-Fi, e il PIN di associazione.
POS|Legge posizione, sorgente del fix, altitudine e stato GPS disponibili sul nodo.
TRUSTED|Configura i due slot di nomi canale considerati trusted da Nexus.
NOISE|Avvia una misura asincrona del rumore RF: prima arriva la conferma, poi il rapporto.
FREQSCAN|Si sposta temporaneamente sulla frequenza indicata, disabilita TX, misura il rumore e ritorna alla configurazione precedente.
NETSCAN|Avvia un'indagine di 60 secondi: invia un traceroute zero-hop e raccoglie i trasmettitori sentiti nella rete.
CLIENTSCAN|Individua client che ripetono i pacchetti, osservando le copie ritrasmesse del pacchetto di conferma del comando.
RSSI|Mostra segnale, SNR, errore di frequenza, coding rate, hop, relay e flag dell'ultimo pacchetto ricevuto.
SHORTRSSI|Restituisce un rapporto RF sintetico in due righe.
RSSITEL|Combina un rapporto RF compatto con le ultime metriche e telemetrie disponibili.
RSSILOG|Mostra gli ultimi pacchetti dal buffer circolare di 32 elementi; per impostazione predefinita ne mostra 5.
SIGSTATS|Classifica il traffico ricevuto come cifrato privato o decifrato noto e mostra il rumore RF.
VERIFYSTATS|Conta i pacchetti senza firma, con firma non valida o con firma XEdDSA verificata.
CRSTATS|Mostra la distribuzione dei coding rate dei pacchetti, separando diretti e ritrasmessi.
CLRSTATS|Azzera le statistiche diagnostiche e i contatori volatili di runtime.
TRANSSTATS|Distribuisce i pacchetti per trasporto: radio, MQTT, UDP, API, interno e canali alternativi.
LORACHIPSTATS|Mostra quanto tempo il chip radio ha trascorso nei diversi stati, campionati a 1 Hz.
FIREWALLSTATS|Mostra contatori di scarto per filtri, bypass dei preferiti e rate limit.
MQTTSTATS|Classifica i pacchetti in base ai flag ok_to_mqtt e via_mqtt.
STATS|Riassume pacchetti trasmessi, ricevuti, errati, duplicati, ritrasmessi, cancellati e scartati dal router.
SEARCHKEY|Cerca nel NodeDB una chiave pubblica completa di 32 byte.
SEARCHRELAY|Trova i nodi del database compatibili con uno specifico byte relay.
RELAYS|Elenca i byte relay osservati e i relativi conteggi di pacchetti diretti o ritrasmessi.
SORTEDRELAYSTATS|Ordina i relay per numero di pacchetti, con un limite top-N facoltativo.
PACKETSTATS|Distribuisce il traffico ricevuto per tipo applicativo PortNum e relativi sottotipi.
SORTEDPACKETSTATS|Ordina i tipi applicativi per volume di pacchetti, con top-N facoltativo.
CHANNELSTATS|Mostra il volume di traffico per gli indici di canale osservati.
SORTEDCHANNELSTATS|Ordina i canali per volume di traffico, con top-N facoltativo.
TRACE|Avvia un traceroute reale dal nodo che esegue il comando verso la destinazione scelta.
SENDSTATUS|Invia un testo libero come Node Status sul canale 0, fino a 79 caratteri.
STATUSPS|Invia come Node Status un riepilogo dei tipi applicativi con più traffico.
WATCH|Mantiene una lista di massimo 8 nodi e calcola statistiche di segnale, hop, relay, intervalli e tipi di pacchetto.
SAVE|Salva la configurazione Nexus corrente dalla RAM nel Vault sulla flash.
LOAD|Ripristina le impostazioni Nexus dal Vault, sostituendo lo stato corrente in RAM.
VAULT|Mostra versione, dimensione e occupazione del Vault; DIFF confronta lo stato salvato con quello in RAM.
FREEZE|Legge o blocca le scritture su flash per NodeDB, archivio warm, stato dispositivo e configurazione.
DBFLUSH|Forza una scrittura immediata del NodeDB su disco anche quando sono attivi i flag di freeze.
BD|Legge o imposta il massimo ritardo casuale delle risposte broadcast e della paginazione.
CHASH|Mostra i canali con gli hash PSK; CH mostra invece i ruoli dei canali.
SETCHNAME|Rinomina un canale individuato tramite indice oppure nome.
SETCHPSK|Imposta la chiave di un canale; la sintassi accetta una PSK in base64.
ADDCH|Crea un canale nel primo slot disponibile, con una chiave facoltativa.
DELCH|Elimina un canale. Il canale primario 0 non può essere eliminato.
CONFIG|Riassume ruolo, intervalli di invio, flag, GPS e posizione configurata.
SETCONFIG|Modifica gli intervalli NodeInfo, telemetria e posizione, oppure Smart Position, posizione fissa e GPS.
SHARE|Genera il link di condivisione del contatto di un nodo presente nel NodeDB.
INFRA|Elenca i nodi di infrastruttura rilevati nella mesh.
MODULES|Elenca i moduli compilati e attivi nel firmware.
FULLCONFIGDUMP|Restituisce una vista paginata completa della configurazione dispositivo e dei moduli.
RATELIMIT|Legge o imposta il limite di pacchetti per ora per ciascuna categoria di traffico Nexus.
RATELIMITSTAT|Mostra stato dei bucket e contatori di pacchetti passati o scartati dal rate limiter.
SKEY|Gestisce 4 chiavi pubbliche amministrative secondarie per l'autorizzazione crittografica remota.
TM|Mostra statistiche e parametri del TrafficManagementModule upstream: deduplicazione, rate limit e cache hop.
TELEMETRY|Mostra in un unico rapporto batteria, occupazione del canale, airtime, alimentazione e ambiente disponibili.
ENV|Legge i sensori ambientali supportati, per esempio temperatura, umidità e pressione.
POWER|Interroga i sensori di alimentazione disponibili per tensione, corrente e potenza.
PMGT|Mostra e modifica la configurazione di risparmio energetico e le temporizzazioni di alimentazione.
WIFI|Mostra o configura lo stato Wi-Fi, SSID e PSK; lo stato restituisce la PSK oscurata.
WIFIOTA|Mostra i metadati del firmware OTA sulle piattaforme ESP32.
MCUINFO|Mostra informazioni dettagliate su chip, core, flash, memoria, temperatura e avvio.
SENSORS|Elenca i sensori I2C rilevati sul bus e le letture disponibili.
GPIO|Legge o imposta pin e modalità GPIO, oppure abilita il monitoraggio dei cambiamenti di stato.
PSRAM|Mostra memoria PSRAM totale, utilizzata e libera.
HEAP|Mostra uso dello heap, blocco libero più grande e frammentazione.
RAM|Mostra un rapporto di memoria con heap, PSRAM, dati Nexus e margine dello stack.
TA|Configura l'avviso quando un altro nodo indirizza un traceroute a questo dispositivo.
META_ALERT|Configura l'avviso quando il nodo riceve una richiesta di metadati.
INALM|Abilita il calcolo legacy INA della potenza, introdotto per la versione 2.7.23.
METRICS|Legge dal NodeDB le ultime metriche disponibili di un altro nodo, come batteria e utilizzo del canale.
UTIL|Mostra occupazione del canale e percentuale di airtime di trasmissione.
SYS|Riassume temperatura del processore, motivo del riavvio e memoria heap.
UPTIME|Mostra il tempo trascorso dall'ultimo avvio del dispositivo.
TEXT|Invia un messaggio di testo broadcast sul canale primario.
TEXTC|Invia un messaggio di testo sul canale indicato da indice.
DM|Invia un messaggio diretto cifrato al nodo indicato da ID o nome breve.
DM-FORWARD|Attiva o disattiva l'inoltro automatico dei DM ricevuti.
DMTEST|Invia un messaggio di prova al mittente del comando per misurare il tempo di andata e ritorno del DM.
PPING|Configura le risposte automatiche ai ping pubblici, con intestazione, metriche e opzioni di risposta.
BELL|Emette un singolo avviso sul buzzer, se presente.
PLAY|Riproduce una melodia RTTTL sul buzzer del dispositivo.
STARWARS|Riproduce la Marcia Imperiale sul buzzer.
OKTOMQTT|Sceglie se i messaggi di testo in uscita impostano il flag ok_to_mqtt.
GOODPRACTICES|Applica gli intervalli suggeriti dal progetto: NodeInfo e posizione a 72 ore, SmartPos spento e adeguamento delle telemetrie attive.
DU|Decodifica un link di condivisione contatto Meshtastic e mostra i campi del nodo condiviso.
MQTT|Legge lo stato MQTT o sceglie le modalità DEFAULT, ALWAYS e STRICT.
SENDPOS|Invia la posizione locale verso DM o canale secondo il contesto del comando.
SENDMYNODE|Invia subito il proprio NodeInfo; la variante SENDNODE invia dal database il NodeInfo di un altro nodo.
ALIAS|Gestisce fino a 16 alias locali di 4 caratteri associati agli ID nodo.
MACRO|Salva ed esegue fino a 4 sequenze di comandi, con passi separati da punto e virgola ed eseguiti ogni 10 secondi.
GROUP|Gestisce 4 nomi di gruppo locali, usati dall'indirizzamento /nexus-group.
CRON|Programma fino a 8 attività sul nodo: periodiche, giornaliere oppure a esecuzione singola.
TIME|Mostra l'orologio RTC: epoca UTC, orario locale e sorgente di sincronizzazione.
SETTIME|Imposta l'orologio con un timestamp Unix in secondi.
REBOOT|Programma il riavvio sicuro del dispositivo con un ritardo obbligatorio di 20 secondi.
LS|Elenca i file presenti nel filesystem interno.
CAT|Legge un file e ne restituisce il contenuto codificato in base64, se non supera 700 byte.
RM|Elimina il file indicato dal filesystem del nodo.
FS|Mostra capacità, spazio utilizzato e spazio libero del filesystem.
JW|Configura il dispositivo LoRaWAN Class A: regione, chiavi, join, sorgenti, uplink e gestione dei downlink.
"""
EDITORIAL = {
    line.split("|", 1)[0]: {"description": line.split("|", 1)[1]}
    for line in DESCRIPTIONS.strip().splitlines()
}

DETAILS = {
    "DROP": {
        "examples": ["DROPS", "DROP TR", "UNDROP TR", "SAVE"],
        "tips": [
            "I tag sono tipi di traffico, non ID di nodo. Consulta i tag nella reference della categoria. Il bypass dei preferiti dipende dalla relativa opzione."
        ],
        "badges": ["SAVE"],
        "related": ["DROPS", "FIREWALL", "FIREWALLSTATS"],
    },
    "INVALID": {
        "examples": ["INVALID", "INVALID NULL", "UNINVALID NULL"],
        "tips": [
            "Per abilitare usa INVALID <regola>; per disabilitare UNINVALID <regola>. Non aggiungere ON/OFF.",
            "Regole: NULL, SPAIN, GERMANY, HW_UNSET, ID_MISMATCH. I filtri geografici usano rettangoli approssimati e agiscono sui pacchetti decodificati.",
        ],
        "badges": ["SAVE"],
    },
    "SECURITY": {
        "examples": ["SECURITY", "SECURITY REQ_SIG ON", "SECURITY ALLOW_DM ON", "SAVE"],
        "tips": [
            "REQ_SIG è OFF per impostazione iniziale: sul canale Nexus può impartire comandi chi ha accesso al canale.",
            "ALLOW_DM abilita i comandi DM solo per mittenti con chiave nella trust list.",
            "BYPASS_RP ON disabilita la protezione replay. I comandi interni locali bypassano il controllo.",
        ],
        "badges": ["SAVE"],
        "related": ["SKEY", "TRUSTED", "VERIFYSTATS"],
    },
    "ZH": {
        "examples": [
            "ZH",
            "ZH LISTS",
            "ZH ADD <relay-hex>",
            "ZH ROUTER ON",
            "ZH PAGED ALL",
            "SAVE",
        ],
        "tips": [
            "La maschera usa il byte relay 0x00-0xFF, non l’ID completo del nodo.",
            "ZH ON sostituisce il meccanismo upstream basato sui preferiti. Con ZH OFF torna quello upstream.",
            "La maschera manuale è salvabile; le liste automatiche restano in RAM. Per rimuovere usa DEL, non REM.",
        ],
        "badges": ["SAVE / RAM"],
        "related": ["SEARCHRELAY", "HOPMASK"],
    },
    "FSIG": {
        "examples": ["FSIG", "FSIG SET 1 DEADBEEF", "FSIG OFF 1"],
        "tips": [
            "8 slot, massimo 16 byte per pattern. Sono supportati esadecimale, base64 e testo."
        ],
        "badges": ["SAVE"],
    },
    "NIGN": {
        "examples": ["NIGN", "NIGN ADD <!id>", "NIGN REM <!id>"],
        "tips": [
            "La rimozione usa REM. La reference non prevede DEL o CLEAR per NIGN."
        ],
        "related": ["IGNORE", "IGNORED"],
    },
    "RATELIMIT": {
        "examples": ["RATELIMIT", "RATELIMIT STATUS", "RATELIMIT TEXT 60"],
        "tips": [
            "Il valore numerico è un limite di pacchetti per ora, non secondi.",
            "I bucket Nexus sono distinti dai parametri del TrafficManagementModule upstream.",
        ],
        "related": ["RATELIMITSTAT", "TM"],
    },
    "SETLORA": {
        "examples": ["LORA-STATUS", "SETLORA <sf> <bw-kHz> <cr> <freq-MHz>"],
        "tips": [
            "I parametri RF devono essere compatibili con gli altri nodi del collegamento.",
            "La riconfigurazione è differita, normalmente di 5 secondi, così la risposta può partire con i parametri precedenti.",
        ],
        "badges": ["Cambio RF"],
        "related": ["LORA-STATUS", "PRESET", "COMPILATION"],
    },
    "PRESET": {
        "examples": ["LORA", "PRESET <nome-preset>", "LORA-STATUS"],
        "tips": [
            "La tabella completa dei preset è disponibile nella reference radio inclusa.",
            "MADRID24 è un preset a 2,4 GHz; TIER MADRID è una tabella multi-SF Sub-GHz.",
        ],
        "badges": ["Cambio RF"],
        "related": ["SETLORA", "TIER"],
    },
    "SETFSK": {
        "examples": ["SETFSK", "SETFSK 50 25 117.3 16", "SETFSK OFF"],
        "tips": [
            "La reference lo indica come sperimentale: verificato in compilazione, non ancora validato al banco su tutti i target.",
            "Lo stato è solo in RAM. Al riavvio si ritorna a LoRa. Il profilo di esempio è Sub-GHz; SX128x richiede bitrate e deviazione compatibili con il proprio chip.",
        ],
        "badges": ["Sperimentale", "RAM"],
        "related": ["SETFLRC", "LORA-STATUS"],
    },
    "SETFLRC": {
        "examples": ["SETFLRC", "SETFLRC 650 3", "SETFLRC OFF"],
        "tips": [
            "Supportato su SX128x e LR2021. I peer devono usare banda e parametri compatibili.",
            "La reference lo indica come sperimentale; lo stato non sopravvive al riavvio.",
        ],
        "badges": ["Sperimentale", "RAM", "SX128x / LR2021"],
    },
    "TX": {
        "examples": ["TX ON", "TX OFF"],
        "tips": [
            "TX OFF disabilita le emissioni radio: la risposta e le successive comunicazioni dipendono dal percorso disponibile."
        ],
        "badges": ["Controllo TX"],
    },
    "SETROLE": {
        "examples": ["ROLE", "SETROLE CLIENT RAM", "SETROLE BASE RAM"],
        "tips": [
            "L’opzione RAM applica il ruolo senza scrittura sulla flash e senza riavvio. Consulta le varianti per i ruoli ammessi."
        ],
        "related": ["ROLE", "VOLT"],
    },
    "SPLIT": {
        "examples": [
            "SPLIT",
            "SPLIT ROOF <preset> PWR=-9 ECHO",
            "SPLIT CLIENT <preset> PWR=-9",
            "SAVE",
        ],
        "tips": [
            "Imposta prima il preset principale. Il comando SPLIT specifica quello alternativo.",
            "SPLIT rifiuta la configurazione se TIER è attivo. Disabilita TIER prima di scegliere SPLIT.",
            "SPLIT MSF richiede LR2021; il detector laterale usa SF superiore al principale.",
        ],
        "badges": ["SAVE"],
        "related": ["TIER", "APC", "PRESET"],
    },
    "TIER": {
        "examples": ["TIER STATUS", "TIER MADRID", "TIER TXCHANNEL 0 SF7", "TIER SAVE"],
        "tips": [
            "Disponibile nei target LR2021. Un detector principale e fino a tre laterali; resta un solo demodulatore.",
            "L’abilitazione di TIER disabilita SPLIT.",
            "TIER CAT usa un detector condiviso 0x1B indicato come non ancora verificato su LR2021.",
        ],
        "badges": ["LR2021", "SAVE"],
        "related": ["SPLIT", "JENCORE", "JRNODE"],
    },
    "LR2021_SF": {
        "examples": ["LR2021_SF", "LR2021_SF 6 7 8:jc"],
        "tips": [
            "Interfaccia di basso livello e solo RAM. Per la configurazione ordinaria persistente usa TIER."
        ],
        "badges": ["LR2021", "RAM"],
    },
    "APC": {
        "tips": [
            "Condivide il record di persistenza SPLIT/APC. Leggi i parametri disponibili nella reference prima di abilitare il controllo automatico."
        ],
        "badges": ["SAVE"],
        "related": ["SPLIT", "SETPOWER"],
    },
    "LNA": {"badges": ["Hardware specifico"]},
    "SETLNA": {"badges": ["Hardware specifico"]},
    "G3": {"badges": ["Station G3"]},
    "NAME": {
        "examples": ["NAME <nuovo-nome-lungo>"],
        "tips": [
            "Il comando assegna un nuovo numero nodo. La reference lo limita a DM o indirizzamento diretto al nodo."
        ],
        "badges": ["Cambia ID nodo"],
        "related": ["OWNER", "FIXMYINFO"],
    },
    "OWNER": {
        "examples": ["OWNER BASE <nome-lungo>"],
        "tips": [
            "Prima il nome breve, massimo 4 caratteri, poi il nome lungo. Anche questo comando assegna un nuovo numero nodo."
        ],
        "badges": ["Cambia ID nodo"],
    },
    "ACC": {
        "tips": [
            "ACC indica l’accelerometro: non è un rapporto su un acceleratore crittografico."
        ]
    },
    "NETSCAN": {
        "tips": [
            "La scansione comprende un invio attivo iniziale; non è una misura esclusivamente passiva."
        ],
        "examples": ["NETSCAN"],
    },
    "WATCH": {
        "examples": [
            "WATCH ADD <!id>",
            "WATCH LIST",
            "WATCH STATS <!id>",
            "WATCH RESET",
            "WATCH CLEAR",
        ],
        "tips": [
            "La lista e tutte le statistiche WATCH sono in RAM e si perdono al riavvio.",
            "Media e deviazione RF si calcolano sui soli pacchetti diretti. Il contatore del relay dominante è un indicatore di maggioranza, non un totale esatto di pacchetti.",
        ],
        "badges": ["RAM", "8 nodi"],
    },
    "SAVE": {
        "examples": ["VAULT DIFF", "SAVE", "VAULT"],
        "tips": [
            "Non rende persistenti gli stati dichiarati solo RAM, per esempio WATCH, HYBRID e modem FSK/FLRC. JenWAN ha il proprio JW SAVE."
        ],
        "related": ["LOAD", "VAULT", "JW"],
    },
    "LOAD": {
        "tips": [
            "Le modifiche Nexus in RAM non salvate vengono sostituite con quelle del Vault."
        ],
        "related": ["VAULT", "SAVE"],
    },
    "VAULT": {"examples": ["VAULT", "VAULT DIFF"], "related": ["SAVE", "LOAD"]},
    "FREEZE": {
        "examples": ["FREEZE", "FREEZE NODEFREEZE ON", "FREEZE OFF"],
        "tips": [
            "I nomi dei sottocomandi sono NODEFREEZE, WARMFREEZE, DEVICEFREEZE e CONFIGFREEZE. FREEZE NODEDB ON non è la sintassi documentata.",
            "DBFLUSH forza comunque la scrittura lasciando invariati i flag.",
        ],
        "related": ["DBFLUSH"],
    },
    "BD": {
        "examples": ["BD", "BD SET 5", "SAVE"],
        "tips": [
            "Intervallo documentato: da 1 a 300 secondi. La risposta broadcast usa un ritardo casuale entro il massimo."
        ],
        "badges": ["SAVE"],
    },
    "SETCHPSK": {
        "examples": ["SETCHPSK <indice-o-nome> <psk-base64>"],
        "tips": [
            "La PSK è accettata in base64: non usare hex, default o none. I canali trusted sono protetti dalle modifiche ordinarie."
        ],
    },
    "SKEY": {
        "examples": ["SKEY 1 <chiave-pubblica>", "SKEY 1 OFF"],
        "tips": [
            "Gestisce chiavi pubbliche di autorizzazione. La forma senza argomenti non viene eseguita."
        ],
        "related": ["SECURITY"],
    },
    "TM": {
        "examples": ["TM", "TM CONFIG"],
        "tips": [
            "TM non è un interruttore generale di attivazione/disattivazione del modulo."
        ],
        "related": ["RATELIMIT"],
    },
    "GPIO": {
        "examples": ["GPIO R <pin>", "GPIO M <pin> IN", "GPIO WATCH <pin>"],
        "tips": [
            "Verifica il pinout della tua scheda prima di impostare modalità o livelli. La forma senza argomenti mostra la sintassi, non lo stato dei pin."
        ],
    },
    "INALM": {
        "tips": [
            "Non è una soglia di allarme: il nome controlla un calcolo legacy INA, nato per la versione 2.7.23."
        ]
    },
    "TA": {
        "examples": ["TA ON 2", "TA OFF"],
        "tips": [
            "La modalità è un numero posizionale: 0 diretto, 1 ritrasmesso, 2 tutti. Non aggiungere la parola MODE."
        ],
    },
    "META_ALERT": {
        "examples": ["META_ALERT ON 2", "META_ALERT OFF"],
        "tips": ["La modalità usa un numero posizionale, come TA."],
    },
    "WIFIOTA": {"badges": ["ESP32"]},
    "DM-FORWARD": {
        "examples": ["DM-FORWARD ON", "DM-FORWARD OFF"],
        "tips": [
            "Non accetta un ID destinazione. Nella reference, un argomento diverso da ON viene interpretato come OFF."
        ],
    },
    "DMTEST": {
        "examples": ["DMTEST"],
        "tips": [
            "Non richiede un argomento: il destinatario del test è il mittente del comando."
        ],
    },
    "MQTT": {
        "examples": ["MQTT", "MQTT DEFAULT", "MQTT STRICT"],
        "tips": [
            "STATUS e CONNECT non sono sottocomandi validi della reference. MQTTSTATS classifica i flag dei pacchetti, non misura il totale RX/TX del gateway."
        ],
    },
    "GOODPRACTICES": {
        "tips": [
            "Imposta NodeInfo e posizione a 72 ore e disabilita Smart Position. Le telemetrie attive con intervallo inferiore a 12 ore vengono portate al minimo di 24 ore."
        ]
    },
    "MACRO": {
        "examples": ["MACRO SET CHECK RSSI; POS; UTIL", "MACRO RUN CHECK"],
        "tips": [
            "Le sequenze si eseguono per nome. I passi sono separati da ; e distanziati di 10 secondi."
        ],
        "badges": ["4 slot", "SAVE"],
    },
    "CRON": {
        "examples": ["CRON LIST", "CRON ADD PER 1800 NOISE", "CRON REM <id>"],
        "tips": [
            "Gli intervalli PER sono in secondi, con minimo 60. Le attività girano sul nodo, non nella pagina web."
        ],
        "badges": ["8 slot", "SAVE"],
    },
    "GROUP": {
        "examples": ["GROUP LIST", "GROUP ADD TEST", "GROUP REM TEST"],
        "tips": [
            "Ogni nodo conserva fino a 4 nomi locali: non esiste una tabella centrale dei membri del gruppo."
        ],
        "badges": ["4 nomi", "SAVE"],
    },
    "VOLT": {
        "examples": ["VOLT LIST", "VOLT <slot> OFF"],
        "tips": [
            "Le soglie possono usare batteria o canali INA. Sono previsti debounce su 3 letture e isteresi di 50 mV.",
            "Le azioni possono eseguire comandi o cambiare lo stato di alimentazione del dispositivo.",
        ],
        "badges": ["4 soglie", "SAVE"],
        "related": ["POWER", "SETROLE"],
    },
    "REBOOT": {
        "examples": ["REBOOT"],
        "tips": [
            "Il ritardo di 20 secondi è obbligatorio. Il nodo interrompe il servizio durante il riavvio."
        ],
        "badges": ["Riavvio"],
    },
    "CAT": {
        "examples": ["LS", "CAT <percorso-file>"],
        "tips": ["Il risultato è base64; i file oltre 700 byte vengono rifiutati."],
    },
    "RM": {
        "examples": ["RM <percorso-file>"],
        "tips": [
            "Elimina il file dal dispositivo. Usa LS per verificare il percorso prima della rimozione."
        ],
        "badges": ["Elimina file"],
    },
    "JENCORE": {
        "examples": [
            "JENCORE STATUS",
            "JENCORE ON",
            "JENCORE CHANNELS",
            "JENCORE CONTACTS",
            "SAVE",
        ],
        "tips": [
            "Richiede una build con NEXUS_ENABLE_JENCORE e l’abilitazione runtime.",
            "I canali JC: gestiscono messaggi di gruppo; le regioni limitano i flood di trasporto. Sono impostazioni indipendenti.",
            "HYBRID resta in RAM. I canali vengono salvati subito; diverse opzioni e regioni usano SAVE, mentre nome advert e policy dedicate hanno il proprio archivio.",
        ],
        "badges": ["Build JenCore", "SAVE / RAM"],
        "related": ["TIER", "SETSYNCWORD"],
    },
    "JRNODE": {
        "examples": [
            "JRNODE STATUS",
            "JRNODE ON",
            "JRNODE MODE BRIDGE",
            "JRNODE TIER <sf>",
            "SAVE",
        ],
        "tips": [
            "Richiede una build con NEXUS_ENABLE_RNODE. TCP usa la porta 7633 e richiede Wi-Fi; BLE usa Nordic UART Service.",
            "BRIDGE condivide la radio con percorsi compatibili. STANDALONE dedica la radio a Reticulum.",
            "JRNODE TIER imposta lo SF RNode: è distinto dalla tabella Multi-SF del comando TIER.",
        ],
        "badges": ["Build RNode", "SAVE"],
        "related": ["TIER", "JENCORE"],
    },
    "JW": {
        "examples": [
            "JW STATUS",
            "JW REGION EU868",
            "JW SOURCE DEVICE ON",
            "JW INTERVAL DEVICE 900",
            "JW TELEMETRY",
            "JW SAVE",
        ],
        "tips": [
            "Richiede una build con NEXUS_ENABLE_JENWAN. È un end device Class A, non un gateway LoRaWAN.",
            "ON da solo non invia dati: occorrono attivazione, sorgenti e intervalli. I downlink arrivano solo nelle finestre RX1/RX2 dopo un uplink.",
            "Le chiavi OTAA/ABP vanno impostate localmente, tramite DM o comando indirizzato a un nodo. Il dispatcher blocca la configurazione delle chiavi via broadcast.",
            "JW CLEAR cancella chiavi e sessione. La persistenza usa JW SAVE in /jenwan.bin.",
        ],
        "badges": ["Build JenWAN", "JW SAVE"],
        "related": ["TELEMETRY", "POS"],
    },
}
for key, values in DETAILS.items():
    EDITORIAL[key].update(values)
EDITORIAL["JENCORE"]["tips"].append(
    "La reference usa MC anche tra gli alias di MACRO. Nella guida vengono preferiti i nomi completi per evitare ambiguità."
)

CATEGORY_INTRO = {
    "basics": "Inizia identificando versione, scheda e opzioni compilate: il catalogo descrive il public build, ma una specifica build può omettere alcune estensioni.",
    "security": "L’autorizzazione dei comandi è distinta dal firewall dei pacchetti. Qui controlli canali fidati, chiavi e requisiti di firma.",
    "nodes": "Consulta e gestisci il NodeDB. I comandi NAME e OWNER assegnano anche un nuovo numero nodo: non sono semplici etichette.",
    "channels": "Gestisci i canali e i parametri Meshtastic. La PSK di SETCHPSK è base64; il canale primario non è eliminabile.",
    "automation": "Le automazioni vengono eseguite dal firmware del nodo. La guida prepara i comandi e può essere chiusa dopo averli configurati sulla radio.",
    "storage": "Molte opzioni Nexus cambiano prima in RAM. Confronta VAULT DIFF, salva con SAVE e usa LOAD per ripristinare. Alcuni sottosistemi hanno archivi propri.",
    "system": "Strumenti per orologio, filesystem e riavvio. CAT restituisce dati base64 e accetta file fino a 700 byte.",
    "firewall": "Decidi quali pacchetti accettare o trasmettere. Le whitelist e blacklist dei canali privati riguardano i canali opachi non configurati sul nodo.",
    "routing": "Regola zero-hop, hop e ritrasmissione. Le maschere relay lavorano sul byte relay, che è diverso dall’ID completo del nodo.",
    "messaging": "I messaggi e i traceroute partono dal nodo che esegue il comando. Puoi quindi diagnosticare e comunicare anche da un nodo remoto amministrato.",
    "observation": "Leggi misure radio e statistiche del traffico. Le scansioni e i test possono generare pacchetti, oltre a osservare la rete.",
    "watch": "WATCH segue fino a 8 nodi. Lista e statistiche sono temporanee; il confronto RF considera i soli pacchetti diretti.",
    "sensors": "Le letture disponibili dipendono dalla scheda e dai sensori presenti. Le funzioni GPIO agiscono sui pin del nodo che riceve il comando.",
    "radio": "Frequenza, SF, banda, coding rate e syncword devono essere compatibili con i peer. Le riconfigurazioni RF sono differite per consentire la risposta.",
    "split": "SPLIT collega un preset principale a uno alternativo. TIER usa più SF sulla stessa frequenza e richiede LR2021. Le due modalità si escludono.",
    "jencore": "JenCore aggiunge il percorso MeshCore, con companion e relay opzionale. Canali di messaggistica e regioni di trasporto sono indipendenti.",
    "rnode": "JenRNode espone un’interfaccia RNode/KISS a un client Reticulum. BRIDGE condivide la radio; STANDALONE la dedica al client.",
    "jenwan": "JenWAN invia telemetria e posizione come dispositivo LoRaWAN Class A. Usa finestre temporanee della radio e conserva sessione e configurazione nel proprio archivio.",
}

RECIPES = [
    {
        "id": "first-check",
        "title": "Conoscere il nodo",
        "summary": "Identifica firmware, hardware e configurazione prima di intervenire.",
        "category": "basics",
        "steps": [
            ["INFO", "Identità e versione del nodo"],
            ["COMPILATION", "Opzioni e piattaforma della build"],
            ["HW", "MCU e chip radio"],
            ["LORA-STATUS", "Parametri radio effettivi"],
            ["SYS", "Stato del sistema"],
        ],
    },
    {
        "id": "rf-check",
        "title": "Diagnosi di un collegamento",
        "summary": "Osserva segnale, vicini e percorso dal nodo che esegue i comandi.",
        "category": "observation",
        "steps": [
            ["RSSI", "Ultimo pacchetto ricevuto"],
            ["NEIGHBORS", "Nodi sentiti direttamente"],
            ["RSSILOG 10", "Storia recente del segnale"],
            ["TRACE <!id>", "Percorso verso il nodo scelto"],
            ["UTIL", "Occupazione del canale e airtime"],
        ],
    },
    {
        "id": "watch-node",
        "title": "Seguire un nodo nel tempo",
        "summary": "Aggiungi un nodo e consulta le sue statistiche di sessione.",
        "category": "watch",
        "steps": [
            ["WATCH ADD <!id>", "Inserisci il nodo nella lista"],
            ["WATCH LIST", "Verifica la lista"],
            ["WATCH STATS <!id>", "Leggi il rapporto dopo aver raccolto traffico"],
            ["WATCH RESET", "Azzera le misure mantenendo gli ID"],
            ["WATCH DEL <!id>", "Rimuovi il nodo al termine"],
        ],
    },
    {
        "id": "filter-trace",
        "title": "Gestire il filtro traceroute",
        "summary": "Esempio reversibile di attivazione e rimozione di un filtro.",
        "category": "firewall",
        "steps": [
            ["DROPS", "Controlla i filtri attivi"],
            ["DROP TR", "Attiva il filtro traceroute"],
            ["FIREWALLSTATS", "Osserva i contatori"],
            ["UNDROP TR", "Rimuovi il filtro dell’esempio"],
            ["VAULT DIFF", "Controlla le differenze prima di salvare"],
        ],
    },
    {
        "id": "save-state",
        "title": "Salvare una configurazione",
        "summary": "Distingui la configurazione in RAM dallo stato salvato nel Vault.",
        "category": "storage",
        "steps": [
            ["VAULT", "Controlla il Vault"],
            ["VAULT DIFF", "Esamina le modifiche non salvate"],
            ["SAVE", "Salva le impostazioni Nexus previste dal Vault"],
            ["VAULT DIFF", "Verifica che non restino differenze nel Vault"],
        ],
    },
    {
        "id": "jencore-read",
        "title": "Controllare JenCore",
        "summary": "Verifica il percorso MeshCore su una build che include JenCore.",
        "category": "jencore",
        "steps": [
            ["COMPILATION", "Controlla le opzioni della build"],
            ["JENCORE STATUS", "Leggi abilitazione e parametri"],
            ["JENCORE IDENTITY", "Identità e chiave pubblica JenCore"],
            ["JENCORE CONTACTS", "Contatti noti"],
            ["JENCORE NEIGHBORS", "Ripetitori già scoperti"],
        ],
    },
    {
        "id": "rnode-check",
        "title": "Controllare JenRNode",
        "summary": "Leggi stato e SF RNode senza cambiare la configurazione della radio.",
        "category": "rnode",
        "steps": [
            ["COMPILATION", "Controlla che la build includa RNode"],
            ["JRNODE STATUS", "Leggi modalità, interfacce e contatori"],
            ["LORA-STATUS", "Controlla i parametri RF effettivi"],
        ],
    },
    {
        "id": "jenwan-check",
        "title": "Verificare un end device LoRaWAN",
        "summary": "Controlla una configurazione JenWAN già predisposta con chiavi, regione e sorgenti.",
        "category": "jenwan",
        "steps": [
            ["JW STATUS", "Leggi join, sorgenti, intervalli e ultimo esito"],
            ["JW TELEMETRY", "Accoda le sorgenti abilitate"],
            ["JW DOWNLINK", "Leggi gli eventuali downlink memorizzati"],
            ["JW SAVE", "Salva configurazione e sessione JenWAN"],
        ],
    },
]
