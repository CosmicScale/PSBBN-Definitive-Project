# PSBBN Definitive Project

| [English](https://github.com/CosmicScale/PSBBN-Definitive-Project/blob/main/README.md) | [Español](https://github.com/CosmicScale/PSBBN-Definitive-Project/blob/main/README-SPA.md) | [Português (Brasil)](https://github.com/CosmicScale/PSBBN-Definitive-Project/blob/main/README-PT-BR.md) | **Italiano** |

[![License: GPL v3](https://img.shields.io/badge/License-GPLv3-blue.svg)](https://github.com/CosmicScale/PSBBN-Definitive-Project/blob/main/LICENSE)  
Questo è il progetto definitivo per il software "PlayStation Broadband Navigator" di Sony (noto anche come BB Navigator o PSBBN) per la console per videogiochi "PlayStation 2" (PS2).

PSBBN è il software ufficiale Sony per PlayStation 2, rilasciato esclusivamente in Giappone. Introdotto nel 2002 in sostituzione dell'OSD della PS2, per funzionare richiedeva sia un disco rigido che un adattatore di rete. Ha aggiunto molte nuove funzionalità:
- Avvio di giochi dal disco rigido
- Accesso a canali online
- Download di giochi completi, demo, video e immagini
- Copia di CD audio e trasferimento di musica su registratori MiniDisc nel Canale Musica
- Visione di video nel Canale Film
- Trasferimento di foto da una fotocamera digitale e visualizzazione nel Canale Foto

La **PSBBN Definitive Project** (in precedenza PSBBN Definitive English Patch) è iniziata nel 2023 come patch in lingua inglese per PSBBN, ma si è costantemente espansa ben oltre il suo ambito originale. Questo progetto ora supporta più lingue e mira a fornire la configurazione definitiva per l'unità interna della PlayStation 2.

Puoi scoprire di più sul software originale PSBBN su [Wikipedia](https://en.wikipedia.org/wiki/PlayStation_Broadband_Navigator) e seguire lo sviluppo di questo progetto sul mio [canale YouTube](https://www.youtube.com/@CosmicScaleFactor).

# Donazioni
Se apprezzi il mio lavoro e desideri supportare lo sviluppo continuo di **PSBBN Definitive Project** e altri progetti relativi a PS2, [puoi fare una donazione al mio Ko-fi](https://ko-fi.com/cosmicscale).

Questo progetto utilizza [Webhook.site](https://webhook.site/) per contribuire automaticamente e segnalare opere d'arte e icone mancanti al [PSBBN Art Database](https://github.com/CosmicScale/psbbn-art-database) e [HDD-OSD Icon Database](https://github.com/cosmicscale/hdd-osd-icon-database). Poiché il progetto è diventato sempre più popolare, stiamo superando il limite offerto da un account gratuito. Un abbonamento a pagamento costa $ 9 al mese o $ 90 all'anno, anche le donazioni aiutano a finanziarlo.

# Dimostrazione Video di PSBBN

[![PSBBN nel 2024](https://github.com/user-attachments/assets/298c8c0b-5726-4485-840d-9d567498fd95)](https://www.youtube.com/watch?v=kR1MVcAkW5M)

# Caratteristiche
Sono disponibili due opzioni di installazione:
- [PSBBN e HOSDMenu](#installa-psbbn-e-hosdmenu) — richiede un adattatore di rete Sony ufficiale[*](#problemi-noti)
- [Solo HOSDMenu](#installa-solo-hosdmenu): supporta sia gli adattatori di rete Sony ufficiali che gli adattatori HDD di terze parti

Entrambe le opzioni di installazione offrono:
- [Programmi di installazione](#installa-psbbn-e-hosdmenu) che semplificano la configurazione
- Supporto per unità più grandi con [APA-Jail](#apa-jail): uno schema di partizionamento ibrido consente a un file system exFAT e PlayStation File System (PFS) di coesistere sulla stessa unità
- Filesystem exFAT utilizzato per l'archiviazione e la gestione semplice di giochi e app homebrew
- Filesystem PFS utilizzato per software di sistema e supporto legacy
- [HOSDMenu](#hosdmenu) — una versione con patch del software HDD-OSD di Sony che offre [molti vantaggi](#hosdmenu) rispetto a FreeHDBoot
- Visualizza, sfoglia e avvia giochi e app direttamente dal [browser](#hosdmenu), rappresentato da [icone 3D](https://github.com/CosmicScale/HDD-OSD-Icon-Database)
- Supporto per l'avvio di giochi con i core di caricamento OPL, [Neutrino](#neutrino) e [Ember](#xyzembrexyz)
- [RetroAchievements](#retroachievements) integrazione per i giochi PS2 supportati, con sblocco degli obiettivi e monitoraggio dei progressi
- [ID gioco](#id-del-gioco) supporto per **Pixel FX Retro GEM**, **MemCard Pro** e **SD2PSX**: funziona con giochi e app installati, nonché con dischi di gioco fisici
- Supporto [MechaPwn](#avvio-dei-dischi-di-gioco-ps1-e-ps2) con patch automatica del logo PS2, che consente l'avvio di importazioni e dischi di backup. Regola anche la modalità video del driver PlayStation per i dischi di gioco PS1 importati
- Include le app [wLaunchELF-R3Z](#wavviaelf-r3z), [R3CONFIGURATOR](#configuratore-r3) e [RiptOPL](#riptopl)
- Un [Programma di Installazione di Giochi e App](#installa-giochi-e-app) che automatizza completamente l'installazione dei giochi PS1 e PS2, nonché delle app homebrew:
  - Crea risorse e scarica grafica e icone per tutti i tuoi giochi e app
  - Compila completamente i file `CFG` con titoli di giochi, descrizioni, modalità video, valutazioni e altro ancora, fornendo informazioni più complete durante la navigazione dei giochi
  - Offre un'opzione per installare hack widescreen per i giochi PS2 abilitando il supporto widescreen 16:9 nei giochi compatibili
  - Offre un'opzione per creare [Schede di Memoria Virtuali](#schede-di-memoria-virtuali) (VMC) per giochi PS2, con supporto per [Gruppi di VMC](#schede-di-memoria-virtuali) sia per giochi PS1 che PS2
  - Configura giochi PS1 multi-disco per abilitare lo scambio del disco
  - Converte i file `.VCD` in `.bin`/`.cue` (PS1) o `.bin`/`.cue` in `.ISO` (PS2)
  - Offre l'opzione per comprimere i file `ISO`
  - Configura Impostazioni di compatibilità OPL per i giochi
  - Aggiunge le app installate al menu di sistema di [HOSDMenu](#hosdmenu)

**Esclusivo per le Installazioni PSBBN:**
- **PSBBN Definitive Patch**: una versione migliorata del software [PSBBN](#psbbn) di Sony che offre [molti vantaggi](#psbbn) rispetto alla versione originale
- Visualizza, sfoglia e avvia i tuoi giochi e le tue app direttamente dalla [Raccolta di giochi](#collezione-di-giochi) con un'interfaccia in stile coverflow
- [Canale musicale](#canale-musicale) per la riproduzione di musica e l'estrazione di CD. Utilizza [Music Installer](#installa-musica) per installare file musicali dal tuo PC (`.mp3`, `.m4a`, `.flac`, `.ogg`)
- [Canale film](#canale-del-cinema) per la riproduzione video. Scarica video dai [canali online](#canale-internet) o utilizza [Movie Installer](#installa-film) per installare file video dal tuo PC (`.mp4,` `.m4v`, `.mkv`, `.vob`, `.pss`, `.psm` e altri formati popolari)
- [Canale foto](#canale-fotografico) per visualizzare l'immagine. Importa immagini da unità USB o fotocamere digitali oppure installale dal tuo PC utilizzando [Photo Installer](#installa-foto) (`.jpg`, `.png`, `.tif`, `.gif`, `.bmp` e altri formati comuni)
- [Canale Internet](#canale-internet) che offre accesso ai mirror dei canali di giochi online originali di vari editori, consentendoti di scaricare trailer e screenshot dei giochi e giocare a classici giochi retrò
- [Extra opzionali](#extra-opzionali) come l'installazione di [PS2 Linux](#installa-ps2linux)

# Registro delle Modifiche

**26 Novembre 2026 - Addio POPStarter! Ciao Ember, RetroAchievements, RiptOPL e Altro!**

<p></p>

[![Aggiornamento PSBBN: Addio POPStarter! Ciao Ember, RetroAchievements, RiptOPL e Altro!](https://github.com/user-attachments/assets/86e29cca-9ee2-4f86-9309-84eacb4e0df9)](https://youtu.be/GaJn694D9LA)

**Nuove Funzionalità:**

**[Installazione del Gioco](#installa-giochi-e-app):**
- Ora selezioni un [core caricatore](#nuclei-del-caricatore) per i giochi PS2 invece di un launcher di giochi. Scegli tra [OPL](#opl) e [Neutrino](#neutrino).
- I giochi PS1 archiviati su [dispositivi esterni](#avvio-di-giochi-ps1-da-smb-e-dispositivi-esterni), come USB o MMCE, ora possono essere visualizzati nella [Raccolta di giochi](#collezione-di-giochi) e nel [Browser](#hosdmenu).
- I giochi multi-disco per PS1 ora visualizzano solo il primo disco nella [Raccolta di giochi](#collezione-di-giochi), [Browser](#hosdmenu) e [RiptOPL](#riptopl).
- Ulteriori illustrazioni, incluse copertine, sfondi, loghi e screenshot, vengono scaricate da OPL Manager Art Database per essere visualizzate in vari caricatori di giochi.
- I file CFG sono completamente popolati con titoli di giochi, descrizioni, modalità video, valutazioni e altro ancora, fornendo informazioni più complete durante la navigazione dei giochi in un caricatore di giochi. Per gli utenti giapponesi, i titoli dei giochi vengono visualizzati in giapponese.

**[Ember](#xyzembrexyz) - il Nuovo Emulatore PS1 Sostituisce POPS e POPStarter:**
- Supporta giochi nel formato `bin/cue`. Non è più necessario convertire i giochi in `.vcd`!
- Un menu interno al gioco semplifica lo scambio dei dischi nei giochi multi-disco.
- Niente più patch di compatibilità per i singoli giochi. La compatibilità è notevolmente migliorata rispetto a POPStarter, con molti giochi precedentemente non giocabili che ora funzionano.
- Non è necessario installare il drivers ATA BDM Assault sulla scheda di memoria PS2.
- Le installazioni di giochi PS1 esistenti vengono automaticamente trasferite da POPS a [Ember](#xyzembrexyz), inclusi i relativi file di salvataggio.

**[RiptOPL](#riptopl) - il Caricatore PS2 di Definitive Frankenstein Sostituisce OPL, NHDDL e POPSLoader:**
- Funge da backend per avviare i giochi PS2 dalla [Collezione di giochi](#collezione-di-giochi) e dal [Browser](#hosdmenu)
- Riduce i tempi di caricamento fino a 12 secondi quando si avviano giochi PS2 dalla [Raccolta di giochi](#collezione-di-giochi) e dal [Browser](#hosdmenu) (con [RetroAchievements](#retroachievements) disabilitato)
- Supporta l'avvio di giochi PS1 e PS2.
- [RetroAchievements](#retroachievements) integrazione per i giochi PS2 supportati, con sblocco degli obiettivi e monitoraggio dei progressi.
- Un menu di gioco per visualizzare gli obiettivi e ripristinare o spegnere la console.
- Supporta il lancio di giochi utilizzando i core [OPL](#opl), [Neutrino](#neutrino) e [Ember](#xyzembrexyz).
- Scegli il [core del caricatore](#nuclei-del-caricatore) in base al gioco.

**[Neutrino](#neutrino) Aggiornato alla Versione V1.8.0-61-G7be8de2:**
- Aggiunge il supporto per i cheat.
- Le patch widescreen sono ora disponibili per gli utenti che selezionano [Neutrino](#neutrino) come [core caricatore](#nuclei-del-caricatore).

**[WLaunchELF_R3Z](#wavviaelf-r3z) Aggiornato alla Versione V4.80:**
- Le note sulla versione sono disponibili [qui](https://github.com/saildot4k/wLaunchELF_R3Z/releases/tag/4.80)

**[PSBBN Definitive Patch V5.0.0](#psbbn) - PSBBN Decompilato:**
- La PSBBN [Raccolta di giochi](#collezione-di-giochi) ora si carica molto più velocemente. Nei test che utilizzavano un SSD con circa 200 giochi, il caricamento richiedeva in precedenza circa 12 secondi. Ora è praticamente istantaneo!
- L'elenco dei giochi è ora memorizzato nella cache e viene controllato per eventuali modifiche solo quando necessario. La prima volta che viene avviata la [Raccolta di giochi](#collezione-di-giochi) o dopo l'installazione o la rimozione dei giochi, il caricamento richiederà più tempo.

<details>
<summary><b>01 novembre 2026 - Aggiornamenti di sistema online ripristinati!</summary></b>

<p></p>

[![Aggiornamento PSBBN: Aggiornamenti di Sistema Online Ripristinati!](https://github.com/user-attachments/assets/f783552d-b7ba-4e5d-a516-cf998b26a353)](https://youtu.be/GNqpk_AuRhk)

- PSBBN ora supporta il download degli aggiornamenti di sistema direttamente sulla console PS2 tramite un server di aggiornamento personalizzato. Questa funzionalità richiede PSBBN Definitive Patch v4.3.0. Aggiorna utilizzando l'opzione [Aggiorna software di sistema PS2](#aggiorna-il-software-di-sistema-ps2).
</details>

<details>
<summary><b>23 ottobre 2026 - Supporto macOS</summary></b>

- Il programma di installazione PSBBN Definitive Project è ora compatibile con macOS. Per i dettagli, vedere [installazione su macOS](#installazione-su-macos).
</details>

<details>
<summary><b>29 settembre 2026 - Supporto Gentoo Linux</summary></b>

- Il programma di installazione PSBBN Definitive Project è ora compatibile con Gentoo Linux. Per i dettagli, vedere [installazione su Linux](#installazione-su-linux).
</details>

<details>
<summary><b>17 settembre 2026: giochi compressi, hack widescreen, programma di installazione homebrew migliorato</summary></b>
<p></p>

[![Aggiornamento PSBBN: Compressione del Gioco, Hack Widescreen, Programma di Installazione Homebrew Migliorato e Altro Ancora!](https://github.com/user-attachments/assets/4dfe26c8-7349-4f14-97d1-e88e616ea599)](https://youtu.be/ImmUr69x57Y)

**Nuove Funzionalità:**

**[Programma di Installazione di Giochi e App](#installa-giochi-e-app):**
- Aggiunta un'opzione per comprimere i file PS2 `ISO` durante l'installazione dei giochi. Abilita questa opzione per risparmiare spazio e inserire più giochi sul tuo disco.
- Aggiunta un'opzione per installare hack widescreen per i giochi PS2, consentendo il vero supporto widescreen 16:9 con un campo visivo più ampio nei giochi compatibili.
- Migliorato il programma di installazione per le app homebrew. Il database delle applicazioni è stato ampliato per contenere dettagli di oltre 500 applicazioni, inclusi titolo, sviluppatore, ID titolo e categoria.
- Il [Selettore giochi](#selettore-di-giochi) ora divide le app homebrew nelle seguenti categorie: emulatori, giochi, scene demo, applicazioni, applicazioni PS1, applicazioni di sistema, strumenti di diagnostica, applicazioni di debug e ambienti runtime. Puoi riorganizzare liberamente le categorie in base alle tue preferenze.
- Sono state aggiunte oltre 500 icone del browser per le applicazioni a [HDD-OSD Icon Database](https://github.com/CosmicScale/HDD-OSD-Icon-Database). Il programma di installazione ora scarica queste icone per visualizzarle nel [Browser di HOSDMenu](#hosdmenu).
- Le applicazioni nel [Browser](#hosdmenu) ora visualizzano la categoria a cui appartengono.
- [R3CONFIGURATOR](#configuratore-r3) è ora assegnato a una [chiave di avvio](#opzioni-di-avvio) e può essere avviato all'avvio tenendo premuto il pulsante *SELECT*.

**[Extra Opzionali](#extra-opzionali):**
- Gli utenti solo HOSDMenu ora possono utilizzare l'opzione [Riassegna i pulsanti Croce e Cerchio](#reassign-croce-and-cerchio-buttons) nel [menu Extra opzionali](#extra-opzionali). In questo modo si scambiano le funzioni dei pulsanti × e ○ in OPL, [wLaunchELF-R3Z](#wavviaelf-r3z) e [R3CONFIGURATOR](#configuratore-r3).

**Miglioramenti e Correzioni di Bug:**
- Titoli generati automaticamente migliorati per le applicazioni `ELF` quando non viene trovata alcuna corrispondenza nel database.
- Le applicazioni con file `title.cfg` mancanti o non validi ora vengono installate correttamente
- Aggiunto l'ordinamento naturale per le applicazioni con accenti nei titoli utilizzando `list-sorter.py`.
- Miglioramento del rilevamento dei numeri romani in `list-sorter.py`
- Rimosse le etichette delle categorie e l'elenco delle applicazioni in ordine alfabetico nel [menu OSDSYS](#hosdmenu).
- Spostata la creazione delle risorse dell'applicazione dopo l'esecuzione del selettore del gioco, impedendo la creazione di risorse non necessarie.
- Risolto il problema con il rilevamento degli errori per i guasti del [selettore del gioco](#selettore-di-giochi).
- Risolto il problema con lo scambio dei pulsanti per [R3CONFIGURATOR](#configuratore-r3).
- Controlli migliorati per [wLaunchELF-R3Z](#wavviaelf-r3z) e [R3CONFIGURATOR](#configuratore-r3) prima di creare collegamenti ad essi.
- Rimuovi le app esistenti assegnate alla chiave di avvio *START* solo se è installato [wLaunchELF-R3Z](#wavviaelf-r3z).
- Rimosso il passaggio non necessario della copia del kernel quando si cambia lingua.
- Monta `__linux.9` solo quando la lingua viene cambiata in giapponese.
- Aggiunto il russo alla selezione della lingua in preparazione alla prossima localizzazione russa.
- Il programma di installazione ora invia al registro un elenco di tutti i file `ELF` installati e le relative cartelle principali.
- Corretta la variabile della lingua inviata al log.
- Risolto il messaggio dell'interfaccia utente "Elaborazione file ELF".
- Rimossi gli script ridondanti `txt_to_icon_sys.py` e `icon_sys_to_txt.py` e i relativi controlli associati.
</details>

<details>
<summary><b>13 agosto 2026: localizzazione ungherese, pacchetti lingue, R3CONFIGURATOR e aggiornamenti wLaunchELF_R3Z</summary></b>

- PSBBN Definitive Project è stato ora completamente localizzato in ungherese. Puoi cambiare la lingua della tua installazione PSBBN dal menu Extra opzionali.
- Tutti i pacchetti lingua sono stati aggiornati con correzioni e traduzioni migliorate.
- R3CONFIGURATOR è stato aggiornato alla [v1.3.1](https://github.com/saildot4k/R3CONFIGURATOR/releases/tag/v1.3.1) e wLaunchELF_R3Z è stato aggiornato alla [v4.76](https://github.com/saildot4k/wLaunchELF_R3Z/releases/tag/v4.76). Per aggiornarli, seleziona "Installa giochi e app" da Menu Principale.
</details>

<details>
<summary><b>29 luglio 2026 - Selettore giochi v2, OSDMenu 1.3.0 e altro ancora!</summary></b>
<p></p>

[![Aggiornamento PSBBN: Selettore di Gioco V2, Menu OSDMenu 1.3.0 e Altro!](https://github.com/user-attachments/assets/4395d7ec-7af4-4954-8e30-7b562c5cef3d)](https://youtu.be/UEsqDorgbew)

**[Selettore del Gioco:](#selettore-di-giochi)**
- Gestisci tutti i tuoi giochi e applicazioni con [Selettore giochi](#selettore-di-giochi) v2.
- Seleziona quali titoli verranno visualizzati nella [Raccolta di giochi](#collezione-di-giochi) e nel [Browser](#hosdmenu).
- Personalizza l'ordine in cui appaiono le categorie, come Giochi PS2, Giochi PS1, Launcher e Applicazioni, dandoti il ​​pieno controllo su come è organizzata la tua libreria.

**Menù OSD:**
- [OSDMenu MBR](#osdmenu-mbr) e [HOSDMenu](#hosdmenu) aggiornati a [v1.3.0](#https://github.com/pcm720/OSDMenu/releases/tag/v1.3.0).
- Tempo di avvio [PSBBN](#psbbn) ridotto.
- Aggiunto supporto per ulteriori [tasti di avvio del gamepad](#opzioni-di-avvio). Tutte le chiavi sono ora supportate tranne `L3` e `R3`.
- [R3CONFIGURATOR](#configuratore-r3) aggiornato alla [v1.3.0](https://github.com/saildot4k/R3CONFIGURATOR/releases/tag/v1.3.0).

**Altre Modifiche:**
- POPSLoader aggiornato all'ultima versione progressiva
- Installazione del drivers ATA BDM Assault più semplice con POPSLoader
- [wLaunchELF_R3Z](#wavviaelf-r3z) aggiornato alla [v4.75](#https://github.com/saildot4k/wLaunchELF_R3Z/releases/tag/v4.75)
- Le impostazioni della lingua per [wLaunchELF_R3Z](#wavviaelf-r3z) e POPSLoader vengono ora impostate automaticamente.
- L'impostazione [Configurazione pulsanti](#reassign-croce-and-cerchio-buttons) per [wLaunchELF_R3Z](#wavviaelf-r3z) è ora impostata automaticamente.
- Aggiunta una traduzione in portoghese brasiliano di [PSBBN Definitive Project README](https://github.com/CosmicScale/PSBBN-Definitive-Project/blob/main/README-PT-BR.md).
- Varie correzioni di bug e pulizia del codice.
</details>

<details>
<summary><b>02 luglio 2026 - Localizzazione migliorata, selettore di giochi, PS1 su exFAT, POPSLoader, wLaunchELF-R3Z e R3CONFIGURATOR</summary></b>
<p></p>

[![Localizzazione Migliorata, Selezione Giochi, PS1 su ExFAT, POPSLoader e Altro!](https://github.com/user-attachments/assets/c1828dbf-e1ba-4c67-8ae0-ccff79f4a524)](https://youtu.be/Bqf8XCfa0QM)  

**Nuove Funzionalità:**
- Un registro delle modifiche viene ora visualizzato prima di [Menu Principale](#menu-principale) ogni volta che viene rilasciato un nuovo aggiornamento.
- Gli script **PSBBN Definitive Project** sono stati completamente localizzati in inglese, giapponese, francese, spagnolo, tedesco, italiano e portoghese brasiliano. La lingua del tuo sistema operativo viene rilevata automaticamente e il progetto viene eseguito in quella lingua, per impostazione predefinita l'inglese se non è disponibile. **Gli utenti Windows** dovranno aggiornare all'ultima versione di **[PSBBN Launcher for Windows](https://github.com/CosmicScale/PSBBN-Definitive-Project/releases/download/latest/PSBBN-Launcher-For-Windows.ps1)** affinché questa funzionalità funzioni.
- Il [programma di installazione del gioco](#installa-giochi-e-app) ora dispone di un [selettore del gioco](#selettore-di-giochi), che ti consente di selezionare quali giochi visualizzare nella [raccolta di giochi](#collezione-di-giochi) e nel [browser](#hosdmenu). Se disponi di una vasta raccolta, limitare il numero di giochi visualizzati può migliorare la tua esperienza di navigazione.
- I giochi PS1 sono ora installati nella partizione exFAT insieme ai giochi e alle app PS2, eliminando le limitazioni di spazio causate da APA. I giochi installati in precedenza rimarranno nella partizione `POPS` e saranno comunque giocabili. Per giocare ai giochi PS1 dalla partizione exFAT, **DEVI** installare i drivers ATA BDM Assault su una scheda di memoria PS2.
- I giochi PS1 archiviati su una [condivisione di rete SMB](#launching-ps1-games-from-smb) possono ora essere avviati dalla [Raccolta di giochi](#collezione-di-giochi) e dal [Browser](#hosdmenu). Inserisci un `POPSTARTER.ELF` rinominato con il prefisso `SB.` nella cartella `POPS`, quindi esegui il [programma di installazione del gioco](#installa-giochi-e-app).
- È stata aggiunta l'applicazione POPSLoader. Ciò ti consente di sfogliare e caricare facilmente i giochi PS1. POPSLoader può essere avviato dalla [Raccolta di giochi](#collezione-di-giochi) o Menu Navigator, dal browser [HOSDMenu](#hosdmenu) o dal menu di sistema e tenendo premuto [△](#opzioni-di-avvio) all'avvio.
- L'integrazione POPSLoader è stata aggiunta al [programma di installazione del gioco](#installa-giochi-e-app), la grafica del gioco viene scaricata automaticamente per tutti i tuoi giochi PS1.
- **wLaunchELF-ISR** è stato sostituito con [wLaunchELF-R3Z](#wavviaelf-r3z), aggiungendo il supporto per la gestione dei file sulla partizione exFAT dell'unità interna. Ora può essere avviato all'avvio tenendo premuto il pulsante [START](#opzioni-di-avvio).
- **OSDMenu Configurator** è stato sostituito con [R3CONFIGURATOR](#configuratore-r3), aggiungendo il supporto multilingue.

**Miglioramenti:**
- [Programma di installazione PSBBN e HOSDMenu](#installa-psbbn-e-hosdmenu) e [programma di installazione solo HOSDMenu](#installa-solo-hosdmenu):
  - Non crea più una partizione `POPS`, consentendo partizioni di musica e contenuti più grandi o una partizione exFAT più grande.
  - La selezione della lingua è stata rimossa. Ora si installa automaticamente nella stessa lingua del tuo sistema operativo, per impostazione predefinita l'inglese se tale lingua non è disponibile.
- [Programma di installazione solo HOSDMenu](#installa-solo-hosdmenu):
  - Consente di riservare spazio per future partizioni APA. È possibile prenotare fino al 50% della capacità dell'unità (massimo 2 TB).
- [Installazione del gioco](https://u0.link):
  - La configurazione della lingua e dei pulsanti ora viene impostata automaticamente in OPL e [R3CONFIGURATOR](#configuratore-r3) per corrispondere alle impostazioni di installazione.
  - I giochi PS2 ora vengono visualizzati per primi nella [Raccolta giochi](#collezione-di-giochi) e nel [Browser](#hosdmenu), seguiti dai giochi PS1 e dalle app homebrew.
  - L'output del [Programma di installazione del gioco](#installa-giochi-e-app) è stato ottimizzato e ora include barre di avanzamento.
  - Ora hai la possibilità di disabilitare i [VMC PS2](#schede-di-memoria-virtuali) se erano stati precedentemente abilitati.
  - Lo spazio disponibile viene ora visualizzato in MB, GB o TB a seconda delle dimensioni.
  - La grafica OPL ora viene salvata direttamente sull'unità PS2.
  - Sono state aggiunte istruzioni per gli utenti **Linux** su dove inserire i file supportati, rispecchiando [PSBBN Launcher for Windows](#installazione-su-windows).
- Tutti i file di registro vengono ora troncati quando superano i 4 MB.
- Il numero di commit corrente **PSBBN Definitive Project** viene registrato nei file di registro.
- A tutti i messaggi di errore è stato aggiunto un collegamento alla [guida alla risoluzione dei problemi](#risoluzione-dei-problemi).
- Aggiornato, ristrutturato e migliorato README.

**Correzioni di Bug:**
- Non è possibile eseguire lo script in modalità non interattiva.
- OPL è stato aggiornato alla v1.2.0-Beta-2245-3e3f34e, risolvendo un problema di lettura della configurazione all'avvio riscontrato da alcuni utenti.
- Il [Music Installer](#installa-musica) ora supporta la gestione dei caratteri internazionali.
- Il [programma di installazione del gioco](#installa-giochi-e-app) ora ignora i file nascosti, impedendone l'installazione.
- Ai file `.ZSO` duplicati viene impedita la decompressione quando sono presenti file `.ZSO` e NHDDL è selezionato come launcher del gioco.
- Visualizza un avviso se manca un file `.bin` durante la conversione in `.iso`. Salta la conversione di `.VCD` se manca il file `.bin`
- Migliorati i controlli per la corretta creazione degli elenchi dei giochi.
- Gestisci correttamente gli ID di gioco duplicati anche quando i file si trovano in cartelle diverse.
- Risolto il problema del troncamento errato dei titoli dei giochi giapponesi nel [Browser](#hosdmenu).
- Il montaggio di `__linux.9` viene ora saltato per le installazioni non giapponesi, consentendo il supporto di unità più piccole.
</details>

<details>
<summary><b>16 aprile 2026 - Compatibilità PS1 migliorata, VMC PS2, aggiornamento OPL e altro!</summary></b>
<p></p>

[![Compatibilità PS1 Migliorata, VMC PS2, Aggiornamento OPL e Altro!](https://github.com/user-attachments/assets/1dc75789-bbd4-45df-9615-7e9bd8bd3ac5)](https://youtu.be/oRm3QIwdf1o)  

- **OPL** aggiornato a **v1.2.0 Beta-2241-39afed2** - risolve i problemi di lettura della configurazione sulla partizione exFAT dell'unità interna
- **NHDDL** aggiornato a **[v1.2.2](https://github.com/pcm720/nhddl/releases/tag/v1.2.2)**
- **[Neutrino](#neutrino)** aggiornato a **[v1.8.0](https://github.com/rickgaiser/neutrino/releases/tag/v1.8.0)** - riduce il tempo di avvio del gioco di circa 4 secondi
- **[Menu OSDM](#osdmenu-mbr)** aggiornato a **v1.2.1** - risolve i problemi con gli argomenti di avvio quando si avviano gli ELF tramite il pulsante del gamepad all'avvio

**[Installazione del Gioco](#installa-giochi-e-app):**
- Assegna il launcher del gioco scelto (OPL o NHDDL) al pulsante □, consentendone l'avvio rapido all'avvio
- Crea un file di configurazione **OPL** sul tuo disco. L'HDD BDM, le app e la grafica sono ora abilitati automaticamente
- I giochi nel formato `ZSO` ora hanno la "Modalità compatibilità 1" abilitata automaticamente nelle loro configurazioni **OPL** per gioco
- Ora è possibile installare più giochi che condividono lo stesso ID titolo, consentendo l'installazione di una varietà di mod
- I giochi PS1 ora presentano un nuovo bordo in stile PSN in PSBBN **[Game Collection](#collezione-di-giochi)**, rendendo più semplice la distinzione tra giochi PS1 e PS2
- Installazione automatica di **[Correzioni HugoPocked POPStarter](https://www.psx-place.com/threads/hugopocked-fixes-for-popstarter.39750/)**, migliorando la compatibilità con oltre 100 giochi PS1

**Correzioni di Bug:**
- **OSDMenu Configurator** ora ha l'immagine corretta nella scheda App in **OPL**
- Risolto il problema con la ridenominazione di `.vcd` in `.VCD` su file system senza distinzione tra maiuscole e minuscole
- Elimina la cartella `neutrino` esistente prima dell'aggiornamento per evitare conflitti
- Garantisce che i file di configurazione del menu OSDMenu terminino con una nuova riga prima di aggiungere contenuto

**README**:
- Nuova sezione [Opzioni di avvio](#opzioni-di-avvio)
- Aggiunta tabella per [tasti di scelta rapida POPStarter](#avviatore-pop)
- Aggiunta Debian all'elenco dei [sistemi operativi consigliati](#installazione-su-linux)
- Aggiunte nuove funzionalità alla sezione [Installa giochi e app](#installa-giochi-e-app).
- Riferimenti modificati da [Neutrino](#neutrino) a NHDDL, riflettendo il modo in cui i giochi ora vengono lanciati
- Miglioramenti generali

**27 Marzo 2026 - Schede di Memoria Virtuali (VMC) per I Giochi PS2**
- Il **[Programma di installazione del gioco](#installa-giochi-e-app)** ora offre la possibilità di abilitare i **[VMC](#schede-di-memoria-virtuali)** per i giochi PS2. Non è necessaria alcuna configurazione aggiuntiva
- Questa funzione è compatibile sia con **OPL** che con **NHDDL**
- Supporta **[Gruppi di VMC](#schede-di-memoria-virtuali)**

**26 Marzo 2026 - Aggiornamento 4.2.0: Nuovi Canali Online Più Localizzazione Francese**
- Software di sistema PSBBN aggiornato alla patch 4.2.0
- Il canale di gioco è stato rinominato **[Canale Internet](#canale-internet)**, riflettendo il suo focus online
- Nuovi canali online aggiunti: BANDAI CHANNEL, So-Net e BIGLOBE
- Scarica il nuovo trailer del gioco in qualità superiore, con miniature
- Il supporto per la lingua francese è ora disponibile per PSBBN
</details>

<details>
<summary><b>05 marzo 2026 - Installatori di film e foto, OSDMenu Configurator e altro ancora!</summary></b>
<p></p>

[![Programmi di Installazione di Film e Foto, OSDMenu Configurator e Altro Ancora!](https://github.com/user-attachments/assets/f0fae1ee-bf04-4aea-88a6-89e030926282)](https://youtu.be/_jKzzsClgOY)

**Più Lingue:**
- Oltre a inglese, giapponese e tedesco, PSBBN è ora disponibile in italiano, portoghese brasiliano e spagnolo

**[Aggiorna il Software di Sistema PS2:](#aggiorna-il-software-di-sistema-ps2)**
- Sostituisce **Aggiornamento software PSBBN**. Questa nuova opzione aggiorna sia il software di sistema **[PSBBN](#psbbn)** che **[OSDMenu](#hosdmenu)**
- **PSBBN Definitive Project** **[Menu Principale](#menu-principale)** ora mostra una notifica quando sono disponibili **aggiornamenti del software di sistema PS2**

**[Installa Film:](#installa-film)**
- L'opzione **[Installa film](#installa-film)** è stata aggiunta al **[Menu Installa contenuti multimediali](#installa-supporto)**
- Ora puoi inserire una varietà di formati video, inclusi `MP4`, `M4V`, `MKV`, `VOB` e altri, nella cartella `movie`
- Selezionando **[Installa filmati](#installa-film)** i file video verranno convertiti nel formato `PSM` supportato da **[PSBBN](#psbbn)**
- I video saranno quindi riproducibili nel **[PSBBN Movie Channel](#canale-del-cinema)**

**[Installa Foto:](#installa-foto)**
- L'opzione **[Installa foto](#installa-foto)** è stata aggiunta al **[Menu Installa media](#installa-supporto)**
- Ora puoi inserire una varietà di formati immagine, inclusi `JPG`, `PNG`, `TIF`, `GIF`, `BMP` e altri, nella cartella `photo`
- Selezionando **[Installa foto](#installa-foto)** i file immagine verranno convertiti in `PNG` e ridimensionati se necessario
- Le immagini saranno quindi visibili nel **[PSBBN Canale foto](#canale-fotografico)**

**[Menu OSDM 1.2.0:](#osdmenu-mbr)**
- Sia **[OSDMenu MBR](#osdmenu-mbr)** che **[HOSDMenu](#hosdmenu)** sono stati aggiornati alla versione 1.2.0. Il registro delle modifiche può essere trovato **[qui](https://github.com/pcm720/OSDMenu/releases)**
- È stata aggiunta l'app **OSDMenu Configurator**. Ciò ti consente di personalizzare la tua console PS2 modificando le impostazioni sia per **[OSDMenu MBR](#osdmenu-mbr)** che per **[HOSDMenu](#hosdmenu)**
- **OSDMenu Configurator** verrà installato la prossima volta che selezionerai **[Installa giochi e app](#installa-giochi-e-app)** da **PSBBN Definitive Project [Menu Principale](#menu-principale)**. Può essere avviato da **[Game Collection](#collezione-di-giochi)** o **[HOSDMenu](#hosdmenu)**

**[Installazioni Solo HOSDMenu:](#installa-solo-hosdmenu)**
- Aumentata la dimensione massima della partizione **[POPS](#avviatore-pop)** a 130 GB.
- Aggiunta la selezione della lingua. La lingua selezionata viene utilizzata dal programma di installazione del gioco per i titoli dei giochi e il **messaggio POPS IGR**
- Gli utenti **[HOSDMenu-only](#hosdmenu)** ora possono cambiare la lingua della loro installazione nel **[Menu Extra opzionali](#extra-opzionali)**

**[Modifica le Impostazioni dello Schermo:](#modifica-le-impostazioni-dello-schermo)**
- Precedentemente bloccato su **[PSBBN](#psbbn)**, ora puoi modificare le impostazioni dello schermo del tuo sistema nel **[Menu Extra opzionali](#extra-opzionali)** su 4:3, Completo o 16:9
- **Nota:** questa impostazione viene utilizzata da alcuni giochi e **[HOSDMenu](#hosdmenu)**. Non modifica le proporzioni di **[PSBBN](#psbbn)** stesso

**[Cancella Cache di Disegni e Icone:](#cancella-cache-di-grafica-e-icone)**
- Nel **[Menu Extra opzionali](#extra-opzionali)**, ora hai la possibilità di cancellare tutte le illustrazioni e le icone scaricate in precedenza e archiviate localmente sul tuo PC
- Potresti voler svuotare la cache se i giochi visualizzano immagini errate o di bassa qualità, poiché ora potrebbero essere disponibili immagini aggiornate
- Eseguendo il **[programma di installazione del gioco](#installa-giochi-e-app)** verranno scaricate le illustrazioni e le icone più recenti

**[PSBBN Launcher For Windows:](#installazione-su-windows)**
- Aggiunto supporto per l'installazione di giochi da un'unità di rete
- Aggiunto un messaggio che visualizza i file supportati per **[Movie Installer](#installa-film)** e **[Photo Installer](#installa-foto)**
- Corretto il messaggio di avviso relativo alla capacità minima dell'unità
- Correzioni di bug

**Correzioni di Bug e Miglioramenti:**
- Abilitato il logo PS2 all'avvio dei dischi fisici dei giochi PS2 per nuove installazioni. Gli utenti che eseguono l'aggiornamento possono attivare questa opzione utilizzando **OSDMenu Configurator**. **[MechaPwn](https://github.com/MechaResearch/MechaPwn)** gli utenti ora possono avviare importazioni e masterizzare i dischi senza saltare il logo PlayStation 2 o incontrare una schermata con il logo danneggiato
- Quando **[riassegni i pulsanti Croce e Cerchio](#reassign-croce-and-cerchio-buttons)**, la tua preferenza viene ora memorizzata e non viene più ripristinata durante l'installazione degli aggiornamenti
- Migliorata l'estrazione dell'ID titolo dai file VCD
- PSBBN Il programma di installazione mostra i requisiti di dimensione tipici per musica e film durante la creazione di partizioni
- Viene utilizzato un file di registro separato durante l'installazione e l'aggiornamento
- Risolto il problema con l'estrazione dell'alimentatore quando i nomi delle cartelle superano i 12 caratteri
- Risolto un problema relativo alla rimozione del **[Menu Navigator shortcut](#collezione-di-giochi)** al riavvio
- Risolti i calcoli relativi alla capacità e allo spazio disponibile per unità inferiori a 128 GB
- Aggiunto un ritardo tra lo smontaggio e il montaggio dei file system per migliorare l'affidabilità
- Risolto il rilevamento degli errori per SQLite
- Download di illustrazioni migliorati per le app `SAS` e `ELF`
</details>

<details>
<summary><b>08 gennaio 2026 - PSBBN Definitive Project: nuovo nome e supporto multilingue</b></summary>
<p></p>

[![PSBBN Definitive Project: Nuovo Nome e Supporto Multilingue](https://github.com/user-attachments/assets/32bb93f2-c009-4b82-ba62-67933ff30e83)](https://www.youtube.com/watch?v=dvCt_ExHwro)

La patch inglese definitiva PSBBN è nata nel 2023 come patch in lingua inglese per PSBBN, questo lavoro si è costantemente espanso ben oltre il suo scopo originale. D'ora in poi, verrà chiamato collettivamente **PSBBN Definitive Project**.

PSBBN è ora disponibile in inglese, tedesco, italiano e nella versione originale giapponese, con una traduzione francese in arrivo. Ti verrà data una scelta di lingue durante l'installazione di PSBBN. La lingua può anche essere modificata successivamente nel **[Menu Extra](#extra-opzionali)**.

Quando la lingua è impostata su giapponese, i titoli dei giochi della regione giapponese vengono visualizzati in giapponese e ordinati in ordine "gojūon" (五十音) sia nella **[Game Collection](#collezione-di-giochi)** che nel **[HOSDMenu Browser](#hosdmenu)**. Inoltre, i canali online originali giapponesi sono accessibili anche dal **[Canale Internet](#canale-internet)**.

**Note di Rilascio Complete**  

- **NOVITÀ!** PSBBN Traduzione tedesca di [Argo707](https://github.com/Argo707)
- Traduzione inglese migliorata
- Canali online originali giapponesi ripristinati

**[Programma di Installazione PSBBN:](#installa-psbbn-e-hosdmenu)**
- Aggiunta un'opzione per selezionare una lingua durante l'installazione di PSBBN
- Selezionando il giapponese verrà installato anche il giapponese originale **[canali online](#canale-internet)**

**[Aggiorna il Software PSBBN:](#aggiorna-il-software-di-sistema-ps2)**
- Ora aggiorna il software di sistema PSBBN e il pacchetto lingua all'ultima versione
- Quando la lingua è impostata sul giapponese, vengono aggiornati anche i canali online

**[Extra Opzionali:](#extra-opzionali)**
- Aggiunta l'opzione per cambiare la lingua di PSBBN nel menu **[Extra opzionali](#extra-opzionali)**

**[Programma di Installazione del Gioco:](#installa-giochi-e-app)**
- Quando la lingua è impostata su giapponese, i titoli dei giochi della regione giapponese verranno visualizzati in giapponese e ordinati in ordine "gojūon" (五十音)
- Il messaggio POPS IGR è installato per la lingua selezionata
- I manuali dei giochi PS1 sono installati per la lingua selezionata

**`TitlesDB_PS1.csv` e `TitlesDB_PS2.csv`:**  
- Aggiunti titoli di giochi giapponesi per tutti i giochi della regione giapponese

**`list-Builder.py`:**
- Aggiornato per gestire i titoli dei giochi giapponesi

**PSBBN Definitive Patch Aggiornato alla V4.1.0**
- Aggiornato il collegamento al nuovo canale Konami per installazioni non giapponesi
- Modificato `fstab` per montare la partizione `channels`

**Generale**:
- La lingua del sistema è ora impostata sulla lingua PSBBN selezionata e non viene più reimpostata su inglese o giapponese all'avvio di PSBBN
- Aggiunti `libicu-dev` e `pkg-config` alle dipendenze
- Migliorato il messaggio IGR POPS inglese
- Aggiunto avviso per impedire l'esecuzione diretta di script interni
- Aggiunto controllo di convalida dell'installazione per interrompere le installazioni non supportate
- **NHDDL** aggiornato alla versione 1.2.1
</details>

<details>
<summary><b>14 novembre 2025 - PSBBN Definitive Patch v4.0 - OSDMenu, adattatori HDD di terze parti e altro ancora!</b></summary>
<p></p>

[![PSBBN Definitive Patch V4.0 - Menu OSDM, Adattatori HDD di Terze Parti e Altro Ancora!](https://github.com/user-attachments/assets/1a3f2d69-6bec-4fe4-aa27-c367f5d98f98)](https://www.youtube.com/watch?v=fT368C90Trc)

**[NUOVO! OSDMenu MBR:](#osdmenu-mbr)**  
Sostituita l'applicazione MBR originale di Sony con **[OSDMenu MBR](#osdmenu-mbr)**, un'alternativa homebrew che:
- Gestisce l'avvio diretto di giochi e app invece di fare affidamento su **BBN Launcher (BBNL)**
- Migliora la velocità di avvio
- I giochi ora si avviano fino a 6 secondi più velocemente
- Elimina la necessità del **PlayStation 2 Basic Boot Loader (PS2BBL)** — **[OSDMenu MBR](#osdmenu-mbr)** supporta nativamente l'avvio di ELF tenendo premuto un pulsante del gamepad all'avvio, riducendo drasticamente i tempi di avvio rispetto a **PS2BBL**
- PS2 Linux ora viene avviato direttamente tenendo premuto ○ all'accensione invece di interrompere l'avvio di **[PSBBN](#psbbn)**
- Rimossa l'app **"Launch Disc"**: è sufficiente inserire un disco di gioco per giocare, con supporto per **[Game ID, MechaPwn e PS1VmodeNeg integrato!](#avvio-dei-dischi-di-gioco-ps1-e-ps2)**
- Migliora la gestione del **[Retro GEM Game ID](#id-del-gioco)**: **[PSBBN](#psbbn)** e **[HOSDMenu](#hosdmenu)** ora impostano entrambi un **Game ID** all'avvio, eliminando la necessità del **Retro GEM Game ID Resetter**
- Quando si utilizza una **MemCard Pro 2 o SD2PSX**, i **VMC** non necessari non vengono più generati quando si avviano giochi PS1 con **[POPStarter](#avviatore-pop)** o altre app homebrew

**[NUOVO! HOSDMenu:](#hosdmenu)**  
Applica le patch a **HDD-OSD** e introduce numerosi miglioramenti:
- Supporta unità più grandi, precedentemente limitato a 1 TB
- Avvia le app homebrew direttamente dal **menu OSDSYS**
- Avvia **[applicazioni compatibili con SAS](#save-application-system-sas)** dalle schede di memoria e dall'unità interna in **[Browser 2.0](#hosdmenu)**
- Supporto per l'avvio di applicazioni da dispositivi MMCE, MX4SIO, UDPBD, iLink e dischi rigidi formattati APA ed exFAT
- GSM integrato per giochi e applicazioni su disco
- Supporto per 1080i e 480p
- E altro ancora: consulta il [repository GitHub](https://github.com/pcm720/OSDMenu) per i dettagli completi

**[NUOVO! Installa PSBBN e HOSDMenu:](#installa-psbbn-e-hosdmenu)**
- Il programma di installazione PSBBN ora installa **[HOSDMenu](#hosdmenu)** insieme a **[PSBBN](#psbbn)**
- Mostra le ultime note sulla versione durante l'installazione e l'aggiornamento
- Supporta unità più piccole: capacità minima ridotta da 200 GB a 32 GB
- Aumentata la dimensione massima della partizione APA a 112 GB
- Dopo il partizionamento, l'eventuale spazio non allocato viene ora assegnato alla partizione **OPL**
- Consiglia agli utenti di controllare [archive.org](https://archive.org/) o di utilizzare una VPN se i download falliscono

**[NUOVO! Installa Solo HOSDMenu:](#installa-solo-hosdmenu)**
- Aggiunge un'opzione per installare solo **[HOSDMenu](#hosdmenu)** (per utenti con adattatori HDD di terze parti)
- Crea una partizione **[POPS](#avviatore-pop)** di dimensioni personalizzate (fino a 118 GB), assegnando automaticamente lo spazio rimanente alla partizione **OPL** (fino a 2 TB)

**[Programma di Installazione del Gioco:](#installa-giochi-e-app)**
- **[Programma di installazione del gioco](#installa-giochi-e-app)** ora richiede **PSBBN Definitive Project v4.0.0** e versioni successive o **[HOSDMenu-only](#installa-solo-hosdmenu)**
- Aggiunge il supporto per le configurazioni solo **[HOSDMenu](#hosdmenu)**
- Aggiornamenti **[OSDMenu MBR](#osdmenu-mbr)** e **[HOSDMenu](#hosdmenu)** se sono disponibili versioni più recenti
- Aggiorna **Menu Navigator** con collegamenti al launcher del gioco selezionato (**OPL** o **NHDDL**), **[HOSDMenu](#hosdmenu)** e **[wLaunchELF_ISR](#wlaunchelf_isr)**
- Aggiorna la configurazione **[HOSDMenu](#hosdmenu)** per visualizzare le app homebrew installate nel **menu OSDSYS**
- Converte automaticamente i file PS1 `BIN/CUE` in `VCD` e i file PS2 `BIN/CUE` in `ISO`
- I giochi PS1 ora vengono copiati e sincronizzati tramite `PFS FUSE` utilizzando `rsync`, con progressi visibili durante il trasferimento
- Copia solo giochi validi e file homebrew durante la sincronizzazione o l'aggiunta di giochi e app — `rsync` ora ignora i file di metadati di Windows `:Zone.Identifier` che potrebbero causare errori di sincronizzazione
- Rende automaticamente maiuscole le estensioni `.VCD` per garantire la compatibilità con **[POPStarter](#avviatore-pop)**
- Spostati `OPNPS2LD.ELF` e `nhddl.elf` in `__system/launcher` e `POPSTARTER.ELF` in `__common/POPS` da exFAT

**`list-Builder.py`:**
- Ora esegue la scansione della partizione PFS `__.POPS` per i file `VCD` invece della cartella locale `POPS`

**`art_Downloader.py`:**
- Convertito `art_downloader` da JavaScript a Python, rimuovendo le dipendenze su Node.js, npm, Puppeteer e Chromium

**[Installa Musica:](#installa-musica)**
- Aggiunge il supporto per album multi-disco utilizzando i numeri dei dischi dai metadati
- Utilizza i metadati **Artista** per gli album e i metadati **Artista** per le singole tracce
- Sostituisce i caratteri non supportati nei metadati con alternative sicure
- Raggruppa chiaramente i file saltati per motivo

**[Programma di Installazione Linux PS2:](#installa-ps2linux)**
- Aggiorna la configurazione **[OSDMenu MBR](#osdmenu-mbr)** per abilitare l'avvio di PS2 Linux.

**[PSBBN Launcher For Windows:](#installazione-su-windows)**
- Capacità minima del disco ridotta da 200 GB a 32 GB
- Le richieste utente sono ora più descrittive
- Impedisce agli utenti di selezionare una cartella WSL per archiviare i propri giochi e contenuti multimediali
- Applica la build 19041 come versione minima di Windows richiesta per eseguire WSL
- Esegue `wsl --install --no-distribution` per garantire che WSL 2 sia disponibile
- Utilizza esplicitamente WSL 2 durante l'installazione di Distribuzione PSBBN
- Controlla che apt abbia installato git con successo; altrimenti esce normalmente
- Aggiornato l'input del numero del disco per supportare valori maggiori di 9
- Esce normalmente se il montaggio del disco fallisce

**NHDDL:**
- Aggiornato alla versione v1.2.0

**`Setup.sh` e `flake.nix`:**
- Aggiunto `bchunk` alle dipendenze

**Archivio Tar della Patch 4.0.0 Definitiva:**
- Risolti i permessi e la proprietà dei file
- Rimossi i file memorizzati nella cache e altri ingombri non necessari, riducendo le dimensioni dell'archivio
- Aggiunte cartelle aggiuntive per i file **[HOSDMenu e HDD-OSD](#hosdmenu)**
- Sostituito **osdboot.elf** crittografato con la versione non crittografata

**Generale:**
- Aggiunto supporto per i sistemi ARM64. Testato su un Raspberry Pi con l'ultima versione del sistema operativo Raspberry Pi
- `BOOT.ELF` sostituito con [conforme a SAS](#save-application-system-sas) [wLaunchELF_ISR](#wlaunchelf_isr) versione 4.43x_isr-bb13043
- Rimosso `PS1VModeNeg.elf`
- Modifica le impostazioni locali da `en_US.UTF-8` a `C.UTF-8` (alcuni sistemi non disponevano di `en_US.UTF-8`), garantendo che l'output dello script e i registri rimangano in inglese e prevenendo i relativi errori
- Migliorata la gestione del montaggio e smontaggio delle partizioni APA
- Correzioni di bug
- Aggiunte licenze software

</details>

<details>
<summary><b>09 settembre 2025 - PSBBN Launcher for Windows: installazione e configurazione semplici</b></summary>
<p></p>

[![PSBBN Launcher For Windows: Installazione e Configurazione Semplici](https://github.com/user-attachments/assets/981e4abc-10b0-49d2-8d52-3e19ea80650b)](https://www.youtube.com/watch?v=O5ZvJoW4oNw)

**[NUOVO! PSBBN Launcher for Windows](#installazione-su-windows)** - Il nuovo modo di installare **PSBBN Definitive Project** su Windows 10 e 11.
Un ringraziamento speciale a Yornn per tutto il suo lavoro su questa funzione.

</details>

<details>
<summary><b>28 agosto 2025 - PSBBN Definitive Patch v3.00 - Programma di installazione musicale, sistema di menu, installazioni più veloci e altro!</b></summary>
<p></p>

[![PSBBN Patch Inglese Definitiva 3.0](https://github.com/user-attachments/assets/3b82d809-28d5-4675-87c2-c7f1abf96ae6)](https://www.youtube.com/watch?v=lUMKZck6G08) 
  
**[NUOVO! Sistema di Menu:](#menu-principale)**
- Nuovo sistema di menu centrale invece di script separati, semplificando la navigazione tra le varie funzionalità di **PSBBN Definitive Project**
- L'installazione ora viene eseguita automaticamente se vengono rilevate dipendenze mancanti

**[NUOVO! Installatore Musicale:](#installa-musica)**
- Installa la musica per la riproduzione sul **[PSBBN Canale musicale](#canale-musicale)**. Formati supportati: `.mp3`, `.m4a`, `.flac` e `.ogg`

**[NUOVO! Programma di Installazione PSBBN:](#installa-psbbn-e-hosdmenu)**
- **[PSBBN](#psbbn)** è passato completamente da ReiserFS (un vecchio filesystem non più supportato) a ext2, consentendo l'accesso diretto a tutte le partizioni BBN
- Il nuovo programma di installazione PSBBN funziona con un archivio tar invece che con un'immagine disco, riducendo le dimensioni del download e migliorando drasticamente i tempi di installazione
- Durante l'installazione, puoi impostare una dimensione personalizzata per la partizione `contents` utilizzata per film e foto (precedentemente limitata a 5 GB)
- Aumentata la dimensione massima delle partizioni Musica, Contenuti e POPS - ora fino a 111 GB

**[NUOVO! Aggiornamento PSBBN:](#aggiorna-il-software-di-sistema-ps2)**
- Permette l'aggiornamento all'ultima versione del Progetto Definitivo direttamente dal menù. Non è necessaria alcuna chiavetta USB o tastiera USB!

**[Programma di Installazione del Gioco:](#installa-giochi-e-app)**
- Il programma di installazione del gioco ora offre una correzione HDTV per i giochi PS1, consentendone la visualizzazione su TV che non supportano 240p
- Correzioni di bug e migliore estrazione dell'ID di gioco per file ISO e VCD.
- Estrae l'ID del gioco direttamente dai file ZSO decomprimendo solo parte dell'immagine del disco; I file ZSO non devono più essere completamente decompressi o rinominati, migliorando notevolmente i tempi di elaborazione

**[Extra:](#extra-opzionali)**
- PS2 Linux è ora un'installazione opzionale. Puoi impostare una dimensione personalizzata per la tua partizione home. PS2 Linux può anche essere reinstallato se riscontri problemi
- Scambia le funzioni dei pulsanti Croce e Cerchio sul controller. Scegli tra il layout standard (Croce = Invio, Cerchio = Indietro) o il layout alternativo (Cerchio = Invio, Croce = Indietro)

**HDD-OSD (Browser 2.0):**
- Nuova icona PSBBN progettata da Yornn
- Nuovo colore di sfondo migliorato durante la visualizzazione delle icone del gioco

</details>

<details>
<summary><b>17 luglio 2025 - Patch definitiva v2.11 - Sicurezza di avvio corretta! Scambio pulsanti, Gruppi di VMC e altro!</b></summary>
<p></p>

[![PSBBN Definitive Patch V2.11](https://github.com/user-attachments/assets/49511803-429b-4cd8-8546-40334be3f244)](https://www.youtube.com/watch?v=kgXe8rlqsr0)

**PSBBN Aggiornato alla Patch Definitiva V2.11**

La patch v2.11 può essere installata eseguendo lo [script di installazione PSBBN](#installa-psbbn-e-hosdmenu) (tutti i dati andranno persi) o tramite la nuova opzione **Aggiorna software PSBBN** nello [script Extra](#extra-opzionali).

**Novità Nella Patch Definitiva V2.11:**
- Sicurezza di avvio patchata. Il controllo di sicurezza CRC nell'ELF di avvio di PSBBN è stato aggirato, consentendo il caricamento di kernel personalizzati.
- I pulsanti × e ○ sono stati invertiti: × ora è Invio e ○ ora è Indietro.
- Aggiunto il supporto per il telecomando DVD della PlayStation 2. I pulsanti `PLAY`, `PAUSE`, `STOP`, `PREV`, `NEXT`, `SCAN` e `DISPLAY` ora possono essere utilizzati durante la riproduzione di musica e film nei canali [Musica](#canale-musicale) e [Film](#canale-del-cinema). Il pulsante `Conferma` può essere utilizzato anche durante la navigazione nei menu.
- La **Guida PlayStation BB** è stata aggiornata per riflettere lo scambio di pulsanti e il trasferimento della [Collezione di giochi](#collezione-di-giochi). È stata aggiunta una nuova sezione dedicata ai Canali Online. Numerosi miglioramenti alla traduzione inglese.
- Migliora il processo di aggiornamento. Per gli aggiornamenti futuri non saranno necessarie un'unità USB e una tastiera.

**`02-PSBBN-Installer.sh`:**
- Ora puoi impostare una dimensione personalizzata per la partizione [POPS](#avviatore-pop). In precedenza, riempiva tutto lo spazio rimanente dopo aver creato la partizione musicale.

**`03-Game-Installer.sh`, `ps2iconmaker.sh` e `txt_To_Icon_Sys.py`:**

- I giochi PS1 multidisco ora supportano lo scambio di dischi senza configurazioni aggiuntive. Per ogni gioco multi-disco viene creato un file `DISCS.TXT`. I giochi multi-disco ora condividono anche una [POPStarter Scheda di Memoria Virtuale (VMC)](#schede-di-memoria-virtuali)
- [POPStarter Gruppi di VMC](#schede-di-memoria-virtuali) per i giochi PS1: i giochi che possono interagire con i rispettivi dati di salvataggio ora condividono un singolo VMC. Ad esempio, le licenze guadagnate in Gran Turismo possono essere trasferite a Gran Turismo 2 e Psycho Mantis di Metal Gear Solid può commentare altri giochi Konami a cui hai giocato.
- I VMC ora mostrano titoli più chiari in **Gestione dati di salvataggio** e **Browser 2.0** con icone personalizzate per ogni gioco e gruppo.
- Il programma di installazione del gioco ora genera automaticamente le icone HDD-OSD (browser 2.0) se non si trovano su [HDD-OSD Icon Database](https://github.com/cosmicscale/hdd-osd-icon-database). Se le immagini di copertina di un gioco sono disponibili in OPL Manager Art Database, verrà generata automaticamente un'icona 3D per il gioco. Vengono create anche icone 3D per i VMC quando è disponibile il logo del gioco. Tutte le icone appena generate vengono automaticamente aggiunte a HDD-OSD Icon Database e le icone mancanti vengono segnalate.
- Risolto un bug per cui potevano essere visualizzate informazioni errate sull'editore per i file `ELF`

**`list-Builder.py`:**

- Migliorata l'estrazione dell'ID di gioco per i casi limite. Ora gestisce ID non standard come `LSP99016.101` e giochi PS1 con file `system.cnf` non standard.

**[Neutrino](#neutrino) Aggiornato alla Versione 1.7.0**

- Il registro completo delle modifiche per [Neutrino](#neutrino) può essere trovato [qui](https://github.com/rickgaiser/neutrino/releases/tag/v1.7.0)

**Open PS2 Loader Aggiornato alla V1.2.0 Beta-2210-6b300b0**
- Aggiunge il supporto per Gruppi di VMC e correzioni di bug.

**WAvviaELF**
- Aggiornato a [wLaunchELF v4.43x_isr](#wlaunchelf_isr). Migliora la stabilità e aggiunge il supporto per exFAT su unità esterne e MMCE (esplorazione della scheda SD su MemCard Pro 2/SD2PSX).

</details>

<details>
<summary><b>05 giugno 2025 - PSBBN Definitive Patch v2.10 – Modifiche al programma di installazione di Big Game e altro!</b></summary>
<p></p>

[![PSBBN Definitive Patch V2.10](https://github.com/user-attachments/assets/ff4e6e5b-8556-4fe2-88b2-99e7eb09121c)](https://www.youtube.com/watch?v=XTacIPOGAwE)

**PFS Shell.elf e HDL Dump.elf:**

- PFS Shell aggiornata per supportare la creazione di partizioni APA da 8 MB
- HDL Dump aggiornato per modificare correttamente le intestazioni

**Immagine Disco PSBBN Aggiornata alla Versione 2.10:**

- Disco creato con una nuova versione di PFS Shell per la piena compatibilità con partizioni APA da 8 MB
- Aggiunto un collegamento diretto alla [Collezione di giochi](#collezione-di-giochi) nel menu principale
- Tempo di avvio migliorato per gli utenti senza cavo Ethernet collegato
- Modificato lo script di avvio per formattare e inizializzare la partizione Musica, consentendole di essere più piccola o più grande di prima.
- Ridotto il ritardo prima che la pressione dei pulsanti venga registrata all'avvio in Linux
- La partizione PS2 Linux ora utilizza `ext2` invece di `reiserfs`
- Rimosse le impostazioni dell'ISP dal menu principale
- Rimosso il collegamento Open PS2 Loader da Menu Navigator (l'utente può aggiungere manualmente un collegamento alla scelta del launcher del gioco)
- Scorciatoie modificate per [LaunchELF](https://github.com/ps2homebrew/wLaunchELF) e Avvia disco
- Aggiornata la pagina Informazioni su PlayStation BB Navigator
- Abilitato l'accesso telnet a PSBBN per scopi di sviluppo
- Correzioni alla traduzione inglese

**`02-PSBBN-Installer.sh`:**

- Impedisce allo script di installare PSBBN Definitive Patch se la versione è inferiore alla 2.10
- Partiziona lo spazio rimanente dei primi 128 GB dell'unità:
  - La partizione musicale ora può variare tra 1 GB e 104 GB
  - La partizione [POPS](#avviatore-pop) ora può variare tra 1 GB e 104 GB
  - Spazio riservato per 800 **partizioni BBNL**
- Rimosso il programma di installazione [POPS](#avviatore-pop) (ora gestito dallo script Game Installer)
- Il codice è stato notevolmente ripulito e ottimizzato

**`03-Game-Installer.sh`:**

- Aggiunto un avviso per gli utenti che utilizzano PSBBN Definitive Patch precedenti alla versione 2.10
- L'unità PS2 ora viene rilevata automaticamente
- Aggiunta un'opzione per impostare un percorso personalizzato per la cartella `games` sul tuo PC
- Consente di aggiungere nuovi giochi e app senza richiedere una sincronizzazione completa
- **BBNL** dimensione della partizione ridotta da 128 MB a 8 MB, consentendo di visualizzare fino a 800 giochi/app nella [Raccolta di giochi](#collezione-di-giochi)
- Risolto un bug che impediva l'avvio dei giochi con numeri in apice nei titoli
- Miglioramenti generali al controllo degli errori e ai messaggi
- Risolti i problemi che rilevavano il successo/fallimento di alcuni comandi `rsync`
- `rsync` ora viene eseguito solo quando necessario
- Processo di aggiornamento migliorato per [POPStarter](#avviatore-pop), OPL, NHDDL e [Neutrino](#neutrino)
- Il programma di installazione del gioco ora installa i file binari [POPS](#avviatore-pop) se mancanti
- Numero ridotto di comandi eseguiti con `sudo`
- I file `ELF` sono ora installati in cartelle e includono un `title.cfg`
- Il codice è stato notevolmente ripulito e ottimizzato

**`list-Builder.py`:**

- Unisci `list-builder-ps1.py` e `list-builder-ps2.py` in un unico script
- Ora estrae gli ID di gioco sia per i giochi PS1 che per quelli PS2

**`list-Sorter.py`:**

- La logica di ordinamento dei giochi è stata spostata qui dagli script precedenti del generatore di elenchi
- L'ordinamento è stato notevolmente migliorato

**Generale**

- Gli script PSBBN Installer e Game Installer ora impediscono al PC di dormire durante l'esecuzione
- Aggiunto un controllo in ogni script per garantire che venga eseguito utilizzando Bash
- Aggiornato README

</details>

<details>
<summary><b>01 maggio 2025 - SAS, HDD-OSD, PS2BBL e altro!</b></summary>

[![SAS, HDD-OSD, PS2BBL e Altro!](https://github.com/user-attachments/assets/be5b32d2-665c-4505-aefe-3c9ab864f72a)](https://www.youtube.com/watch?v=vpbHlS8nY58)

- Aggiunto il supporto per [Save Application System (SAS)](#save-application-system-sas). I file `PSU` ora possono anche essere inseriti nella cartella locale `games/APPS` sul tuo PC e verranno installati dallo script `03-Game-Installer.sh`
- Aggiunto il supporto per HDD-OSD allo script `03-Game-Installer.sh`. Le icone 3D ora vengono scaricate da [HDD-OSD Icon Database](https://github.com/cosmicscale/hdd-osd-icon-database)
- Nuovo script: [04-Extras.sh](#extra-opzionali). Aggiunta la possibilità di installare HDD-OSD e [PlayStation 2 Basic Boot Loader (PS2BBL)](#playstation-2-basic-boot-loader-ps2bbl)
- Crea le tue icone HDD-OSD con i [modelli di icone HDD-OSD](https://github.com/CosmicScale/HDD-OSD-Icon-Database/releases/download/v1.0.0/HDD-OSD-Icon-Templates.zip)
- Traduci PSBBN utilizzando il [Pacchetto di traduzione](https://github.com/CosmicScale/PSBBN-Definitive-Project/issues/299) per localizzare il software in diverse lingue.

</details>

<details>
<summary><b>28 marzo 2025 - Launcher Homebrew e altro!</b></summary>
<p></p>

[![Launcher per Homebrew e Altro!](https://github.com/user-attachments/assets/57e7842c-f5b5-46b0-950e-246eebfb0e4a)](https://www.youtube.com/watch?v=q9LvE_OPIPo)

- Open PS2 Loader aggiornato alla versione 1.2.0-Beta-2201-4b6cc21:
  - Modalità UDMA BDM massima limitata a UDMA4 per evitare problemi di compatibilità con vari adattatori SATA/IDE2SD
- Aggiunto un manuale per i giochi PS1. È possibile accedervi dalla [Raccolta di giochi](#collezione-di-giochi) selezionando un gioco, premendo **△** e quindi selezionando **Manuale**
- Transizione a **BBN Launcher (BBNL)** versione 2.0:
  - Eliminato il supporto PFS a favore del caricamento di OPL, [POPStarter](#avviatore-pop), [Neutrino](#neutrino) e file di configurazione dalla partizione exFAT per accelerare l'inizializzazione.
  - Spostato **BBNL** nell'intestazione APA per migliorare ulteriormente i tempi di caricamento.
  - Rimossa la dipendenza dai file [POPStarter](#avviatore-pop) `ELF` rinominati per avviare i VCD PS1; [POPStarter](#avviatore-pop) viene ora avviato direttamente con un argomento di avvio.
  - [NHDDL](https://github.com/pcm720/nhddl) ora si avvia in modalità ATA, migliorando i tempi di avvio ed evitando potenziali messaggi di errore.
- Aggiornato [Neutrino](#neutrino) alla versione 1.6.1
- NHDDL aggiornato alla versione MMCE + HDL Beta 4.17
- Aggiunta copertina dai [backup del database artistico di OPL Manager](https://oplmanager.com/site/index.php?backups). La grafica dei giochi PS2 ora viene visualizzata in OPL/NHDDL
- Aggiunto il supporto homebrew allo script `03-Game-Installer.sh`. I file `ELF` inseriti nella cartella locale `games/APPS` sul tuo PC verranno installati e verranno visualizzati nella [Raccolta di giochi](#collezione-di-giochi) in PSBBN e nella scheda App in OPL
- Le app ora supportano [ID gioco](#id-del-gioco) sia per Pixel FX Retro GEM che per MemCard Pro/SD2PSX

</details>

<details>
<summary><b>19 febbraio 2025 - Launcher BBN, Neutrino e NHDDL</b></summary>
<p></p>

[![Lanciatore BBN, Neutrino e NHDDL](https://github.com/user-attachments/assets/8007d102-3019-4037-8c52-24d1454777da)](https://www.youtube.com/watch?v=0vpSiAa6ITc)

- [OPL-Launcher-BDM](https://github.com/CosmicScale/OPL-Launcher-BDM) è stato sostituito da **BBN Launcher (BBNL)**
- Aggiunto il supporto [Neutrino](#neutrino). Ora puoi scegliere tra Open PS2 Loader e [Neutrino](#neutrino) come launcher del gioco
- Quando si utilizza Neutrino come launcher del gioco, NHDDL può essere utilizzato per effettuare impostazioni specifiche per il gioco

</details>

<details>
<summary><b>22 gennaio 2025: ID gioco, database artistico PSBBN, tutorial aggiornato e altro!</b></summary>

[![ID Gioco, Database Artistico PSBBN, Tutorial Aggiornato e Altro!](https://github.com/user-attachments/assets/1bae03fe-b3eb-447e-99da-8f184279a848)](https://www.youtube.com/watch?v=sHz0yKYybhk)

- Aggiunto il supporto [ID gioco](#id-del-gioco) per Pixel FX Retro GEM, nonché per MemCard Pro 2 e SD2PSX. Funziona sia con i giochi PS1 che PS2
- I giochi PS2 ora si avviano fino a 5 secondi più velocemente
- Risolto il conflitto con i dispositivi di archiviazione di massa (USB, iLink, MX4SIO). I giochi ora si avviano senza problemi se questi dispositivi sono collegati
- Le app ora si aggiornano automaticamente quando sincronizzi i giochi
- L'art downloader è stato migliorato per catturare molte più illustrazioni
- Migliorata la gestione degli errori nello script di installazione PSBBN
- Lo script di installazione è stato modificato per funzionare su ambienti Linux live senza problemi
- Aggiunto supporto per distribuzioni Linux basate su Arch e Fedora oltre a Debian
- Aggiunti prompt di conferma al Script di installazione PSBBN durante la creazione di partizioni
- Immagine PSBBN aggiornata alla versione 2.01:
  - Imposta il layout della tastiera USB sull'inglese americano. Premi `ALT+~` per alternare tra kana e input diretto
  - Correzioni minori alla traduzione inglese
- Aggiunti Open PS2 Loader e il disco di avvio alla [Raccolta di giochi](#collezione-di-giochi)
- Lo script Game Installer è stato aggiornato per creare ed eliminare partizioni di gioco secondo necessità. Dì addio a quei fastidiosi segnaposto "Prossimamente..."!
- I file inseriti nelle cartelle `CFG`, `CHT`, `LNG`, `THM` e `APPS` sul tuo PC verranno ora copiati sull'unità PS2 durante la sincronizzazione del gioco
- Gli script ora si aggiornano automaticamente quando è disponibile un aggiornamento
- Grafica ottimizzata
- Presentazione del [database artistico PSBBN](https://github.com/CosmicScale/psbbn-art-database)
- Se l'opera d'arte non viene trovata nel [database artistico PSBBN](https://github.com/CosmicScale/psbbn-art-database), viene effettuato un tentativo di download da IGN. I download di opere d'arte da IGN ora vengono aggiunti automaticamente al [database artistico PSBBN](https://github.com/CosmicScale/psbbn-art-database) e anche le opere d'arte mancanti vengono segnalate automaticamente. Gli invii manuali sono benvenuti, vedere la [pagina GitHub del database artistico PSBBN](https://github.com/CosmicScale/psbbn-art-database) per i dettagli

</details>

<details>
<summary><b>11 dicembre 2024 - PSBBN Patch inglese definitiva 2.0</b></summary>
<p></p>

[![PSBBN Patch Inglese Definitiva 2.0](https://github.com/user-attachments/assets/608c9430-25d8-4918-8111-023eac16ab62)](https://www.youtube.com/watch?v=ooH0FjltsyE)

- Rilascio iniziale della versione patch 2.0
- I canali online Bandai e SCEI sono stati aggiunti al canale di gioco
- PS2 Linux dual-boot
- [wLaunchELF](https://github.com/ps2homebrew/wLaunchELF) preinstallato
- Supporto per HDD di grandi dimensioni: non più limitato a 128 GB
- Presentazione di [APA-Jail](#apa-jail), che consente alle partizioni APA di PlayStation di coesistere con una partizione exFAT
- Presentazione di [OPL-Launcher-BDM](https://github.com/CosmicScale/OPL-Launcher-BDM), che consente di avviare i giochi PS2 archiviati nella partizione exFAT dall'interno di PSBBN
- Presentazione dello [script di installazione PSBBN](#installa-psbbn-e-hosdmenu):
  - Installa PSBBN, [binari POPS e POPStarter](#avviatore-pop)
  - Partizionare i primi 128 GB dell'unità come APA:
    - Creare fino a 700 partizioni di avvio OPL
    - Partizione musicale di dimensioni personalizzate da 10 GB a un massimo di 97 GB
    - Spazio rimanente assegnato alla partizione [POPS](#avviatore-pop) per i giochi PS1
  - Crea una partizione exFAT con spazio su disco oltre i primi 128 GB per l'archiviazione di giochi PS2
- Presentazione dello [script di installazione del gioco](#installa-giochi-e-app):
  - Automatizza completamente l'installazione dei giochi PS1 e PS2
  - Crea tutte le risorse e i metadati
  - Scarica le illustrazioni dei giochi da IGN

</details>  

# Guida All'installazione
**PSBBN Definitive Project** è stato completamente localizzato in inglese, giapponese, francese, spagnolo, tedesco, italiano, portoghese brasiliano e ungherese. La lingua del tuo sistema operativo viene rilevata automaticamente e il progetto viene eseguito in quella lingua, per impostazione predefinita l'inglese se non è disponibile.

## Requisiti
Per un'esperienza ottimale, si consiglia un modello PS2 Fat (serie da SCPH-30000 a SCPH-55000).

**Requisiti Minimi:**
- Adattatore HDD di terze parti
- HDD IDE o SATA (minimo 32 GB[*](#problemi-noti))

**Configurazione Consigliata:**
- Adattatore di rete ufficiale Sony
- Scheda di aggiornamento adattatore SATA Kaico o BitFunx
- SSD SATA (da 256 GB a 2 TB)

**Note:**
- Si consiglia un SSD SATA per [PSBBN](#psbbn), poiché una migliore velocità di accesso casuale si traduce in una maggiore reattività del menu.
- [PSBBN](#psbbn) non supporta adattatori HDD di terze parti[*](#problemi-noti). Gli adattatori di terze parti sono supportati solo per [installazione solo HOSDMenu](#installa-solo-hosdmenu).
- [PSBBN](#psbbn) e [HOSDMenu](#hosdmenu) sono entrambi compatibili con i modelli PS2 Slim SCPH-700xx che utilizzano un IDE Resurrector (o mod hardware equivalente) e i primi modelli PS2 (serie da SCPH-10000 a SCPH-18000) con un box HDD esterno ufficiale. [Per entrambe le configurazioni è necessaria una configurazione aggiuntiva](#console-precedenti-scph-1000018000-e-slim-scph-700xx).

**PSBBN Definitive Project** richiede un PC x86-64 o ARM64 per l'installazione. Sono supportati anche i Mac Apple Silicon. Collega l'HDD o l'SSD al computer tramite SATA o un adattatore USB.

## Installazione su Linux
Sono supportate le distribuzioni basate su Debian a 64 bit che utilizzano `apt`, le distribuzioni basate su Arch che utilizzano `pacman`, le distribuzioni basate su Fedora[*](#risoluzione-dei-problemi) che utilizzano `dnf` e le distribuzioni basate su Gentoo che utilizzano `emerge`. Anche i sistemi basati su Nix sono supportati tramite fiocchi. Le distribuzioni consigliate sono Linux Mint, Debian e per Raspberry Pi, Raspberry Pi OS.

**PSBBN Definitive Project È Una Versione Progressiva. per Ottenere Aggiornamenti Automatici e le Ultime Correzioni di Bug, È Necessario Installare gli Script Utilizzando `git Clone`.**

Installa git, per le distribuzioni basate su Debian esegui:
```
sudo apt update
sudo apt install git
```
Clonare il repository:
```
git clone https://github.com/CosmicScale/PSBBN-Definitive-Project.git
```
È quindi possibile passare alla directory `PSBBN-Definitive-Project` ed eseguire `PSBBN-Definitive-Patch.sh`:
```
cd PSBBN-Definitive-Project
./PSBBN-Definitive-Patch.sh
```
## Installazione su MacOS
Installa [Homebrew](https://brew.sh) se non è già installato. Se `brew` richiede gli strumenti da riga di comando di Xcode, installali ed esegui nuovamente `brew`.

**PSBBN Definitive Project È Una Versione Progressiva. per Ottenere Aggiornamenti Automatici e le Ultime Correzioni di Bug, È Necessario Installare gli Script Utilizzando `git Clone`.**

Clonare il repository:
```
git clone https://github.com/CosmicScale/PSBBN-Definitive-Project.git
```
È quindi possibile passare alla directory `PSBBN-Definitive-Project` ed eseguire `PSBBN-Definitive-Patch.sh`:
```
cd PSBBN-Definitive-Project
./PSBBN-Definitive-Patch.sh
```
**NOTA:**  
- Durante l'installazione di [PSBBN e HOSDMenu](#installa-psbbn-e-hosdmenu) o [solo HOSDMenu](#installa-solo-hosdmenu), verrà visualizzata una finestra di avviso con il messaggio: "Il disco collegato non era leggibile da questo computer". Fai clic su **Ignora** per ignorare l'avviso.
- Uscire sempre da **[PSBBN Definitive Project Menu Principale](main-menu)** premendo `q`. Prima di scollegare l'unità, espellila dal Finder.

## Installazione su Windows
Il modo consigliato per installare **PSBBN Definitive Project** su Windows è utilizzare **PSBBN Launcher for Windows**. **PSBBN Launcher for Windows** è compatibile con le edizioni Windows 10 e 11 Home; altre edizioni potrebbero non essere compatibili. Per un'esperienza senza problemi, assicurati che Windows sia completamente aggiornato.

**Esercitazione Video:**

[![PSBBN Launcher For Windows: Installazione e Configurazione Semplici](https://github.com/user-attachments/assets/981e4abc-10b0-49d2-8d52-3e19ea80650b)](https://www.youtube.com/watch?v=O5ZvJoW4oNw)

**Abilitazione della Virtualizzazione:**  
Potrebbe essere necessario abilitare la modalità SVM (per CPU AMD) o VT-x (per CPU Intel) nelle impostazioni del BIOS se non è già abilitata. Le istruzioni su come eseguire questa operazione possono essere trovate [qui](https://www.elevenforum.com/t/enable-or-disable-cpu-virtualization-in-uefi-bios-firmware-settings-on-windows-pc.4928/).

Scarica **PSBBN Launcher for Windows [qui](https://github.com/CosmicScale/PSBBN-Definitive-Project/releases/download/latest/PSBBN-Launcher-For-Windows.ps1)**.

**Imposta la Policy di Esecuzione di PowerShell:**  
Prima di eseguire lo script per la prima volta, è necessario modificare la policy di esecuzione in PowerShell:
1. Apri una nuova finestra di PowerShell dal **menu Start** cercando **PowerShell** e seleziona **Esegui come amministratore**.
2. Digita il seguente comando e premi Invio:

```
Set-ExecutionPolicy -ExecutionPolicy Unrestricted
```

**Ora Sei Pronto per Eseguire lo Script:**  
Fare clic con il pulsante destro del mouse su `PSBBN-Launcher-For-Windows.ps1` e selezionare **Esegui con PowerShell**.

La sceneggiatura:
- Configura automaticamente il **[Sottosistema Windows per Linux (WSL)](https://learn.microsoft.com/en-us/windows/wsl/about)**
- Richiede di selezionare l'unità di destinazione per l'installazione **[PSBBN e HOSDMenu](#installa-psbbn-e-hosdmenu)** o un'unità su cui è già installata un'installazione esistente
- Ti verrà chiesto di selezionare una cartella locale sul tuo PC in cui verranno gestiti giochi e contenuti multimediali (ad esempio, C:\PSBBN).
- Avvia **PSBBN Definitive Project** **[Menu Principale](#menu-principale)**

**Accesso a PSBBN Definitive Project Menu Principale in Futuro:**  
È sufficiente fare clic con il pulsante destro del mouse su `PSBBN-Launcher-For-Windows.ps1` e selezionare **Esegui con PowerShell**

**NOTA:**  
È normale che l'unità selezionata venga smontata in Windows durante l'esecuzione dello script. Uscire sempre da **[PSBBN Definitive Project Menu Principale](main-menu)** premendo `q`. Ciò garantisce che l'unità venga smontata in modo sicuro da WSL e restituita a Windows. Per le unità USB, ricordati di espellerle anche dalla barra delle applicazioni di Windows prima di scollegarle.

Se riscontri problemi durante l'esecuzione di **PSBBN Launcher for Windows**, consulta **[risoluzione dei problemi](#problemi-nellesecuzione-dello-script)**.

## Menu Principale
Se è la prima volta che esegui lo script o se mancano le dipendenze richieste, il processo di installazione installerà automaticamente tutto il necessario prima che venga visualizzato Menu Principale.

Da Menu Principale avrai le seguenti opzioni:

1. [Installa PSBBN e HOSDMenu](#installa-psbbn-e-hosdmenu) (è richiesto l'adattatore di rete ufficiale Sony)
Esegue una nuova installazione di [PSBBN](#psbbn) e [HOSDMenu](#hosdmenu)

2. [Installa solo HOSDMenu](#installa-solo-hosdmenu) (adattatori HDD di terze parti supportati)
Esegue una nuova installazione [HOSDMenu](#hosdmenu)

3. [Aggiorna il software di sistema PS2](#aggiorna-il-software-di-sistema-ps2)
Aggiorna un'installazione esistente di [PSBBN](#psbbn) e [HOSDMenu](#hosdmenu) alla versione più recente

4. [Installa giochi e app](#installa-giochi-e-app)
Installa giochi PS1 e PS2, oltre ad app homebrew.

5. [Installa supporto](#installa-supporto)
    1. [Installa musica](#installa-musica)
    2. [Installa film](#installa-film)
    3. [Installa foto](#installa-foto)
    4. [Imposta posizione multimediale](#imposta-la-posizione-del-supporto)
    5. [Inizializza partizione musicale](#inizializza-la-partizione-musicale)

6. [Extra opzionali](#extra-opzionali)
    1. [Installa PS2 Linux](#installa-ps2linux)
    2. [Riassegna i pulsanti Croce e Cerchio](#reassign-croce-and-cerchio-buttons)
    3. [Cambia lingua](#cambia-lingua)
    4. [Modifica impostazioni schermo](#modifica-le-impostazioni-dello-schermo)
    5. [Cancella cache di illustrazioni e icone](#cancella-cache-di-grafica-e-icone)

## Installa PSBBN e HOSDMenu
Questa opzione installa sia [PSBBN](#psbbn) che [HOSDMenu](#hosdmenu). È richiesto un adattatore di rete Sony ufficiale[*](#problemi-noti). Il programma di installazione esegue le seguenti azioni:
- Formatta l'unità per un'installazione pulita
- Scarica il software di sistema e il pacchetto lingua [PSBBN](#psbbn) più recenti da [archive.org](https://archive.org/)
- Installa [PSBBN](#psbbn), [OSDMenu MBR](#osdmenu-mbr) e [HOSDMenu](#hosdmenu)
- Imposta la lingua dell'interfaccia in modo che corrisponda al tuo sistema operativo (l'impostazione predefinita è l'inglese se non disponibile)
- Se la lingua è impostata sul giapponese, scarica e installa [Canali online](#canale-internet) da [archive.org](https://archive.org/)
- Richiede di partizionare l'unità

Hai **114 GB** disponibili e ti verrà chiesto di selezionare una dimensione per le seguenti partizioni:
- Musica (utilizzata da [Canale musicale](#canale-musicale))
- Contenuti (utilizzati da [Canale film](#canale-del-cinema) e [Canale foto](#canale-fotografico))

Facoltativamente è possibile riservare spazio sull'unità per uso futuro. Questo spazio non viene allocato e può essere utilizzato successivamente per le partizioni APA. Se prevedi di installare PS2 Linux, riserva almeno 3 GB.

Viene quindi creata una partizione exFAT utilizzando lo spazio rimanente su disco (fino a 2 TB) per archiviare giochi e app.

## Installa Solo HOSDMenu
Questa opzione installa [HOSDMenu](#hosdmenu) senza [PSBBN](#psbbn) ed è compatibile con adattatori HDD di terze parti. Il programma di installazione esegue le seguenti azioni:
- Formatta l'unità per un'installazione pulita
- Installa [OSDMenu MBR](#osdmenu-mbr) e [HOSDMenu](#hosdmenu)
- Imposta la lingua dell'interfaccia in modo che corrisponda al tuo sistema operativo (l'impostazione predefinita è l'inglese se non disponibile)
- Richiede di partizionare l'unità

Facoltativamente è possibile riservare spazio sull'unità per uso futuro. Questo spazio non viene allocato e può essere utilizzato successivamente per le partizioni APA. È possibile prenotare fino al 50% della capacità dell'unità (massimo 2 TB).

Viene quindi creata una partizione exFAT utilizzando lo spazio rimanente su disco (fino a 2 TB) per archiviare giochi e app.

## Aggiorna il Software di Sistema PS2
Selezionando questa opzione viene verificata la presenza online delle ultime versioni del **PSBBN System Software**, **Language Pack**, [Online Channels](#canale-internet) e [OSDMenu](#hosdmenu), quindi installa automaticamente tutti gli aggiornamenti disponibili. Tutti i tuoi giochi, impostazioni e dati personali rimangono intatti.

## Installa Giochi e App
Il **programma di installazione del gioco** automatizza completamente l'installazione dei giochi PS1 e PS2, nonché delle app homebrew:
- Rileva automaticamente l'unità PS2
- Per gli utenti Linux, consente di impostare un percorso personalizzato sul PC per archiviare giochi e app prima dell'installazione
- Offre la possibilità di [sincronizzare](#sincronizza-tutti-i-giochi-e-le-app) i giochi e le app sul tuo PC con l'unità PS2 o di [aggiungere ulteriori](#aggiungi-altri-giochi-e-app) giochi e app
- Ti offre la possibilità di scegliere tra OPL o [Neutrino](#neutrino) per il core del caricatore PS2
- Assegna [RiptOPL](#riptopl), [R3CONFIGURATOR](#configuratore-r3) e [wLaunchELF-R3Z](#wavviaelf-r3z) al [pulsante di avvio](#opzioni-di-avvio)
- Installa tutti gli aggiornamenti disponibili per [RiptOPL](#riptopl), [Neutrino](#neutrino), [wLaunchELF-R3Z](#wavviaelf-r3z) e [R3CONFIGURATOR](#configuratore-r3)
- Offre un'opzione per abilitare [RetroAchievements](#retroachievements) per i giochi PS2 supportati
- Offre un'opzione per installare hack widescreen per i giochi PS2, consentendo il vero supporto widescreen 16:9 con un campo visivo più ampio nei giochi compatibili.
- Offre la possibilità di applicare una correzione HDTV per i giochi PS1, utile per gli utenti con una TV che non supporta 240p
- Converte automaticamente i giochi PS2 in formato `BIN/CUE` in `ISO` se inseriti nella cartella `CD` sul PC e i giochi PS1 in formato `VCD` in `BIN/CUE` se inseriti nella cartella Cartella `Ember` sul tuo PC
- Quando OPL è selezionato come core del caricatore, offre l'opzione di comprimere i file `ISO` in `ZSO`, consentendo l'installazione di più giochi sull'unità
- Per i giochi nel formato `ZSO`, la "Modalità compatibilità 1" viene abilitata automaticamente nelle configurazioni [RiptOPL](#riptopl) per gioco
- Crea [Schede di Memoria Virtuali (VMC)](#schede-di-memoria-virtuali) per tutti i giochi PS1, con la possibilità di abilitare VMC per tutti i giochi PS2. Crea anche [Gruppi di VMC](#schede-di-memoria-virtuali) che consentono ai giochi compatibili di condividere salvataggi, sbloccare funzionalità e bonus in base ai giochi a cui hai giocato
- Configura giochi PS1 multi-disco per abilitare lo scambio del disco
- Crea tutte le risorse inclusi metadati, grafica e icone per tutti i tuoi giochi e app:
  - Scarica le illustrazioni per PSBBN [Game Collection](#collezione-di-giochi) dal [PSBBN Art Database](https://github.com/CosmicScale/psbbn-art-database) o IGN se non trovate nel database
  - Contribuisce automaticamente alle illustrazioni del gioco scaricate da IGN e segnala le illustrazioni mancanti al [PSBBN Art Database](https://github.com/CosmicScale/psbbn-art-database)
  - Scarica le copertine dei giochi PS2 e PS1 da [OPL Manager Art Database](https://oplmanager.com) per visualizzarle in [RiptOPL](#riptopl) e altri lanciatori di giochi
  - Popola i file `CFG` con titoli di giochi, descrizioni, modalità video, valutazioni e altro per la visualizzazione in [RiptOPL](#riptopl) e altri lanciatori di giochi
  - Scarica le icone per il [Browser](#hosdmenu) da [HDD-OSD Icon Database](https://github.com/cosmicscale/hdd-osd-icon-database). Se le icone non sono disponibili, ma le immagini per un gioco sono disponibili in [OPL Manager Art Database](https://oplmanager.com), le icone 3D verranno create automaticamente
  - Contribuisce automaticamente alle icone HDD-OSD e segnala le icone mancanti a [HDD-OSD Icon Database](https://github.com/cosmicscale/hdd-osd-icon-database)
- Puoi selezionare quali giochi e app homebrew visualizzare nella [Raccolta di giochi](#collezione-di-giochi) e nel [Browser](#hosdmenu)
- Crea **partizioni di avvio** che consentono l'avvio di giochi e app selezionati installati sull'unità, insieme ai giochi PS1 archiviati su una condivisione di rete SMB o su un'unità esterna come USB, dalla [Raccolta di giochi](#collezione-di-giochi) e dal [Browser](#hosdmenu)
- Aggiorna i collegamenti per le app homebrew in [PSBBN Menu Navigator](#collezione-di-giochi) e in [HOSDMenu](#hosdmenu) **menu OSDSYS**
- Abilita BDM HDD, app e grafica nel file di configurazione [RiptOPL](#riptopl)
- Imposta la lingua e la [configurazione dei pulsanti](#reassign-croce-and-cerchio-buttons) nei file di configurazione [RiptOPL](#riptopl), [wLaunchELF-R3Z](#wavviaelf-r3z) e [R3CONFIGURATOR](#configuratore-r3) in modo che corrispondano alle impostazioni di installazione

**NOTA:**  
Per utilizzare la compressione `ZSO` per i giochi PS2, devi selezionare OPL come core del caricatore. Poiché né [Neutrino](#neutrino) né [RetroAchievements](#retroachievements) supportano i file `ZSO`, ti verranno fornite due opzioni:
- Avvia i file `ZSO` esistenti utilizzando il core del caricatore OPL e disabilita [RetroAchievements](#retroachievements).
- Decomprimere eventuali file `ZSO` esistenti.

### Sincronizza Tutti I Giochi e le App
Questa opzione aggiorna il contenuto della memoria della tua PS2 in modo che corrisponda al contenuto della cartella selezionata sul tuo PC. Tutti i nuovi giochi o app vengono copiati e quelli rimossi dal PC vengono eliminati dalla console.

Lo script ti consente di impostare un percorso personalizzato sul tuo PC per archiviare i giochi da installare. Inserisci semplicemente i file nella sottocartella corretta:
- I file `ISO`, `ZSO` o `BIN/CUE` per PS2 vanno nella cartella `CD`
- I file `ISO` per PS2 o `ZSO` nella cartella `DVD`
- PS1 File `VCD` o `BIN/CUE` nella cartella `Ember`
- File `ELF` o file `PSU` [conformi a SAS](#save-application-system-sas) nella cartella `APPS`

Per aggiungere o eliminare giochi e app, modifica semplicemente il contenuto della cartella sul PC, quindi seleziona **Sincronizza tutti i giochi e le app**.

### Aggiungi Altri Giochi e App
In alternativa, puoi aggiungere giochi e app homebrew direttamente al file system exFAT sull'unità PS2 inserendo:
- File PS2 `ISO` o `ZSO` nelle cartelle `CD` o `DVD`
- File PS1 `BIN/CUE` nella cartella `Ember`
- File `ELF` o file `PSU` [conformi a SAS](#save-application-system-sas) nella cartella `APPS`

Inoltre, verranno installati tutti i nuovi giochi o app trovati nella cartella selezionata sul tuo PC. Come per la sincronizzazione, posiziona:
- i file PS2 `ISO`, `ZSO` o `BIN/CUE` nella cartella `CD`
- i file PS2 `ISO` o `ZSO` nella cartella `DVD`
- PS1 `VCD` o File `BIN/CUE` nella cartella `Ember`
- File `ELF` o file `PSU` [conformi a SAS](#save-application-system-sas) nella cartella `APPS`

Selezionando **Aggiungi giochi e app aggiuntivi** vengono scaricati metadati e grafica per tutti i contenuti appena aggiunti.

Giochi e app possono essere eliminati manualmente dal filesystem exFAT sull'unità PS2. Selezionando **Aggiungi giochi e app aggiuntivi** verranno rimossi anche tutti i titoli eliminati dalla [Raccolta di giochi](#collezione-di-giochi) e dal [Browser](#hosdmenu).

### Save Application System (SAS)
**Save Application System (SAS)** è un nuovo standard per la distribuzione di applicazioni homebrew per PS2. Tutte le app conformi a SAS sono compresse in un file `PSU` e includono icone e metadati, rendendolo il modo consigliato per [installare app homebrew](#installa-giochi-e-app) su [PSBBN](#psbbn) e [HOSDMenu](#hosdmenu). Puoi scaricare app compatibili con SAS da [PS2 Homebrew Store](https://ps2homebrewstore.com/).

### Applicazioni ELF per L'homebrew
Quando si installano applicazioni nel formato `ELF`, il file viene confrontato con un database. Ciò consente al programma di installazione di recuperare il titolo, lo sviluppatore, l'ID del titolo e la categoria dell'applicazione, nonché di scaricare automaticamente la grafica e l'icona appropriate. Per ottenere risultati ottimali, si consiglia di non modificare il nome del file `ELF`.

### Avvio di Giochi PS1 da SMB e Dispositivi Esterni
I giochi PS1 nel formato `.VCD` memorizzati su una condivisione di rete SMB o su un dispositivo esterno come USB o MMCE, possono essere avviati da [Raccolta giochi](#collezione-di-giochi) e [Browser](#hosdmenu). Prima di eseguire il programma di installazione del gioco:
1. Installa i tuoi giochi PS1 e i file di supporto richiesti sul tuo dispositivo esterno. Le istruzioni possono essere trovate [qui](https://nathanneurotic.github.io/POPSTARTERINFO/)
2. Inserisci i file `POPSTARTER.ELF` rinominati con il prefisso `SB.` per SMB o il prefisso `XX.` per altri dispositivi esterni nella cartella `POPS`, sul tuo PC o direttamente sull'unità della tua PS2

### Selettore di Giochi
Quando esegui il programma di installazione del gioco, ti verrà presentato un elenco di tutti i giochi e le applicazioni installati, consentendoti di scegliere quali titoli visualizzare nella [Raccolta di giochi](#collezione-di-giochi) e nel [Browser](#hosdmenu). Se disponi di una vasta raccolta, limitare il numero di titoli visualizzati può migliorare la tua esperienza di navigazione.

È possibile visualizzare fino a 800 titoli nella [Raccolta di giochi](#collezione-di-giochi) e nel [Browser](#hosdmenu). Tutti i giochi PS1 e PS2, oltre alle app homebrew, rimarranno disponibili in [RiptOPL](#riptopl). Le prime 200 app verranno visualizzate anche nel **menu OSDSYS** di [HOSDMenu](#hosdmenu).

Puoi anche personalizzare l'ordine in cui appaiono le categorie, come Giochi PS2, Giochi PS1, Launcher e Applicazioni, dandoti il ​​pieno controllo su come è organizzata la tua libreria.

## Installa Supporto
**NOTA: Queste Funzionalità Sono Riservate Solo agli Utenti PSBBN.**  

Seleziona **Installa supporto** da Menu Principale e ti verrà presentata la seguente opzione:
1. [Installa musica](#installa-musica)
2. [Installa film](#installa-film)
3. [Installa foto](#installa-foto)
4. [Imposta posizione multimediale](#imposta-la-posizione-del-supporto)
5. [Inizializza partizione musicale](#inizializza-la-partizione-musicale)

### Installa Musica
Installa la musica per la riproduzione sul [canale musicale PSBBN](#canale-musicale). Per utilizzare Music Installer, è necessario eseguire **PSBBN Definitive Patch versione 3.00 o successiva**. Se in precedenza hai effettuato l'aggiornamento da una versione precedente, devi prima [Inizializzare la partizione musicale](#inizializza-la-partizione-musicale).

I formati supportati sono `.mp3`, `.m4a`, `.flac` e `.ogg`. I metadati di ciascun file devono includere il titolo dell'album e il numero della traccia. Inserisci i tuoi file musicali nella cartella predefinita `music` sul tuo PC oppure scegli una posizione personalizzata utilizzando [Imposta posizione multimediale](#imposta-la-posizione-del-supporto) e posiziona i file nella sottocartella `music`.

### Installa Film
Installa video per la riproduzione su [PSBBN Movie Channel](#canale-del-cinema). Per utilizzare Movie Installer, è necessario eseguire **PSBBN Definitive Patch versione 3.00 o successiva**. Il tuo PC deve avere anche un processore x86.

Il Movie Installer supporta `MP4`, `M4V`, `MKV`, `VOB` e altri formati popolari, nonché i formati video PlayStation 2 `pss` e `psm`. I video più brevi vengono codificati con un bitrate più elevato rispetto ai video più lunghi. Dovresti limitare la durata del video a 2 ore e 15 minuti; i video più lunghi potrebbero essere codificati in modo inadeguato o non riuscire a convertire.

Inserisci i file video nella cartella predefinita `movie` sul tuo PC oppure scegli una posizione personalizzata utilizzando [Imposta posizione multimediale](#imposta-la-posizione-del-supporto) e inserisci i file nella sottocartella `movie`.

### Installa Foto
Installa le immagini per visualizzarle sul [Canale foto PSBBN](#canale-fotografico). Per utilizzare Photo Installer, è necessario eseguire **PSBBN Definitive Patch versione 3.00 o successiva**.

Formati supportati tra cui `JPG`, `PNG`, `TIF`, `GIF`, `BMP` e altri. Inserisci i file di immagine nella cartella predefinita `photo` sul tuo PC oppure scegli una posizione personalizzata utilizzando [Imposta posizione multimediale](#imposta-la-posizione-del-supporto) e inserisci i file nella sottocartella `photo`.

### Imposta la Posizione del Supporto
Imposta una posizione personalizzata per la tua cartella `media`. La musica deve essere inserita in una sottocartella `music`, i video devono essere inseriti in una sottocartella `movie` e le immagini devono essere inserite in una sottocartella `photo`.

### Inizializza la Partizione Musicale
Questa opzione cancella tutti i dati musicali e reimposta il database musicale utilizzato da [PSBBN Canale musicale](#canale-musicale). Utilizza questa opzione se hai eseguito l'aggiornamento da una versione di **PSBBN Definitive Patch** inferiore alla 3.0 e desideri utilizzare [Music Installer](#installa-musica). Puoi anche utilizzare questa opzione se riscontri problemi con il [Canale musicale](#canale-musicale).

## Extra Opzionali
Seleziona **Extra opzionali** da Menu Principale e ti verrà presentata la seguente opzione:
1. [Installa PS2 Linux](#installa-ps2linux)
2. [Riassegna i pulsanti Croce e Cerchio](#reassign-croce-and-cerchio-buttons)
3. [Cambia lingua](#cambia-lingua)
4. [Modifica impostazioni schermo](#modifica-le-impostazioni-dello-schermo)
5. [Cancella cache di illustrazioni e icone](#cancella-cache-di-grafica-e-icone)

### Installa PS2Linux
**NOTA: Questa Funzione È Riservata Solo agli Utenti PSBBN.**  

PlayStation 2 Linux è un kit ufficiale di Sony che ha trasformato la PS2 in un personal computer basato su Linux.
L'opzione **Installa PS2 Linux** ti consente di installare o reinstallare PS2 Linux.

Per utilizzare questa funzionalità è necessario:
- Prenota almeno 3 GB di spazio durante l'[installazione PSBBN](#installa-psbbn-e-hosdmenu).
- Avere installato PSBBN Definitive Project versione 4.0.0 o successiva.

Quando reinstalli PS2 Linux:
- Se Linux era preinstallato con la tua versione di PSBBN Definitive Project, tutti i dati PS2 Linux verranno cancellati, inclusa la tua directory home.
- Se hai installato o reinstallato Linux utilizzando l'opzione **Installa Linux PS2**, verranno reinstallati solo i file di sistema; i file personali nella directory home non verranno interessati.

Quando installi PS2 Linux per la prima volta o reinstalli una versione preinstallata con PSBBN Definitive Project, ti verrà richiesto di scegliere la dimensione della tua directory home. La directory home è il luogo in cui vengono archiviati i file e le applicazioni personali.

**Note:**  
- Per avviare PS2 Linux, accendi la console PS2, quindi tieni premuto il pulsante ○ sul controller. PS2 Linux verrà quindi avviato.
- PS2 Linux richiede una tastiera USB; un mouse è facoltativo ma consigliato.
- Gli account utente `root` e `ps2` sono entrambi configurati con la password predefinita `password`.
- Per avviare un'interfaccia grafica, digitare `startx` sulla riga di comando.
- Avviando il browser web **Dillo** si aprirà un mirror del vecchio sito web ufficiale di PS2 Linux, dove potrai trovare un'ampia gamma di software da scaricare e provare.

### Riassegna I Pulsanti Croce e Cerchio
Questa opzione ti consente di scambiare le funzioni dei pulsanti × e ○ sul controller. Puoi scegliere tra il layout standard (× = entra, ○ = dietro) o il layout alternativo (○ = entra, × = dietro), a seconda delle tue preferenze.

**NOTA: Questa Funzione Si Applica Solo a [PSBBN](#psbbn), [RiptOPL](#riptopl), [WLaunchELF-R3Z](#wavviaelf-r3z) e [R3CONFIGURATOR](#configuratore-r3). Non Scambia il Layout dei Pulsanti Con [HOSDMenu](#hosdmenu).**

### Cambia Lingua
Quando è installato [PSBBN](#psbbn), questa opzione modifica la lingua di sistema di PSBBN e i manuali dei giochi PlayStation per i giochi PS1 archiviati su [dispositivi esterni](#avvio-di-giochi-ps1-da-smb-e-dispositivi-esterni). Seleziona tra inglese, tedesco, italiano, portoghese brasiliano, spagnolo, francese, ungherese e giapponese originale. Altre lingue verranno aggiunte con futuri aggiornamenti. Per gli utenti giapponesi, scarica e installa anche le versioni giapponesi dei [Canali online](#canale-internet).

Sia per gli utenti [PSBBN](#psbbn) che [HOSDMenu](#hosdmenu), questa opzione cambia anche la lingua per [RiptOPL](#riptopl), [wLaunchELF-R3Z](#wavviaelf-r3z), [R3CONFIGURATOR](#configuratore-r3), così come la preferenza della lingua utilizzata dal [Programma di installazione del gioco](#installa-giochi-e-app).

Dopo aver cambiato la lingua, si consiglia di eseguire nuovamente il [programma di installazione del gioco](#installa-giochi-e-app) e selezionare *Aggiungi giochi e app aggiuntivi* per aggiornare i titoli e le descrizioni dei giochi nella lingua selezionata.

### Modifica le Impostazioni dello Schermo
[PSBBN](#psbbn) normalmente blocca le impostazioni di sistema dello schermo su **4:3**. Questa opzione consente di modificare le impostazioni dello schermo. Puoi scegliere tra **4:3**, **Intero** e **16:9**. Questa impostazione viene utilizzata da alcuni giochi e da [HOSDMenu](#hosdmenu). Non modifica le proporzioni di [PSBBN](#psbbn) stesso.

Questa opzione imposta anche la modalità di visualizzazione [RiptOPL](#riptopl) su widescreen.

### Cancella Cache di Grafica e Icone
Questa opzione rimuove tutte le illustrazioni e le icone del gioco archiviate localmente sul tuo PC. Alla successiva esecuzione del programma di installazione del gioco, verrà eseguita la scansione della raccolta dei giochi, quindi verranno scaricati e applicati nuove copie delle illustrazioni e delle icone richieste.

Potresti voler svuotare la cache se i giochi visualizzano immagini errate o di bassa qualità, poiché ora potrebbero essere disponibili immagini aggiornate.

# Guida per L'utente

## Opzioni di Avvio
Puoi tenere premuti i pulsanti del controller mentre accendi la console PS2 per modificare la modalità di avvio del sistema:

| Pulsante | Software di sistema PS2 | Comportamento di avvio |
|--------|---------------------|----------------------------------------------------|
| Nessuno | PSBBN + HOSDMenu | Avvia automaticamente [PSBBN](#psbbn) |
| Nessuno | Solo HOSDMenu | Avvia automaticamente [HOSDMenu](#hosdmenu) |
| ✕ | PSBBN + HOSDMenu | Stivali [HOSDMenu](#hosdmenu) |
| ○ | PSBBN + HOSDMenu | Avvia [PS2 Linux](#installa-ps2linux) (se installato) |
| □ | Qualsiasi configurazione | Stivali [RiptOPL](#riptopl) |
| START | Qualsiasi configurazione | Stivali [wLaunchELF-R3Z](#wavviaelf-r3z) |
| SELECT | Qualsiasi configurazione | Stivali [R3CONFIGURATOR](#configuratore-r3) |

## PSBBN
PlayStation Broadband Navigator (noto anche come BB Navigator e PSBBN) è un sistema operativo ufficiale PlayStation 2 rilasciato esclusivamente in Giappone. Offre canali per [giochi](#collezione-di-giochi), [musica](#canale-musicale), [film](#canale-del-cinema), [foto](#canale-fotografico) e [servizi Internet](#canale-internet).

La **Patch Definitiva** ne migliora ed estende le funzionalità, offrendo:
- Una traduzione completa del software BB Navigator giapponese versione 0.32: tutti i file binari, i file XML, le texture e le immagini sono stati tradotti[*](#problemi-noti)
- Disponibile in inglese, tedesco, italiano, portoghese brasiliano, spagnolo, francese, ungherese e giapponese originale
- Supporto per console PS2 di tutte le regioni; il software originale era limitato alle console giapponesi
- [OSDMenu MBR](#osdmenu-mbr) — un sostituto homebrew del programma MBR originale di Sony con numerosi miglioramenti rispetto all'implementazione originale
- Un `osdboot.elf` patchato per aggirare il controllo di sicurezza CRC, consentendo l'uso di kernel personalizzati
- Supporto per HDD di grandi dimensioni: originariamente limitato a 128 GB. Le unità fino a 2 TB sono ora supportate utilizzando [APA-Jail](#apa-jail)
- Aggiornamenti di sistema online reindirizzati a un server personalizzato, consentendo l'installazione degli aggiornamenti patch definitivi direttamente sulla tua console.
- [Avvia dischi di gioco PS1 e PS2](#avvio-dei-dischi-di-gioco-ps1-e-ps2) con supporto per Game ID, MechaPwn e PS1VmodeNeg integrato
- Caricamento più rapido di elenchi di giochi di grandi dimensioni nella [Raccolta di giochi](#collezione-di-giochi)
- Una partizione musicale fino a 114 GB per circa 180 album[*](#problemi-noti); originariamente limitato a 5 GB
- Una partizione dei contenuti fino a 114 GB per l'archiviazione di film e foto; originariamente limitato a 5 GB
- Un collegamento diretto alla [Raccolta di giochi](#collezione-di-giochi) nel **Menu principale** per un accesso rapido
- Controlli di autorizzazione DNAS ignorati per consentire l'accesso ai [canali online](#canale-internet)
- [Canali online](#canale-internet) di Sony, Hudson, EA, Konami, Capcom, Namco, KOEI, Bandai, So-Net e BIGLOBE
- [Canali online](#canale-internet) originali giapponesi in giapponese sulle installazioni giapponesi e in inglese su tutte le altre installazioni
- Funzionalità **Lettore audio** aggiunta di nuovo al [Canale musicale](#canale-musicale) da una versione precedente di PSBBN, consentendo la compatibilità con i registratori MiniDisc NetMD[*](#problemi-noti)
- Pagine di manuale e risoluzione dei problemi relative alla funzione **Lettore audio** aggiunte nuovamente al manuale dell'utente
- La tastiera su schermo QWERTY giapponese è stata sostituita con la tastiera su schermo inglese americana[*](#problemi-noti)
- Un'opzione per scambiare le funzioni dei pulsanti × e ○
- Un'opzione per modificare le impostazioni dello schermo (normalmente bloccato 4:3), con modalità selezionabili: 4:3, Intero e 16:9.
- Supporto per il telecomando DVD di PlayStation 2[*](#problemi-noti)

Per i dettagli completi su tutte le funzionalità e una guida per l'utente completa, fare riferimento alla **Guida BB di PlayStation**, accessibile dal **Menu principale**.

### Collezione di Giochi
Puoi trovare la **Collezione di giochi** nel **Menu principale** PSBBN. Questo è il primo menu che vedi all'avvio di PSBBN.
- Se installati utilizzando il [programma di installazione del gioco](#installa-giochi-e-app), tutti [le app e i giochi selezionati](#selettore-di-giochi) verranno visualizzati nella raccolta utilizzando un'interfaccia in stile cover flow.
- I giochi si dividono in Giochi PS2 e Giochi PS1.
- I giochi sono ordinati in ordine alfabetico e organizzati per serie, con le voci all'interno di ciascuna serie ordinate per data di rilascio.
- Quando la lingua è impostata sul giapponese, i titoli dei giochi della regione giapponese vengono visualizzati nel loro giapponese originale e ordinati in ordine "gojūon" (五十音).
- Le app homebrew sono suddivise nelle seguenti categorie: emulatori, giochi, demoscene, applicazioni, applicazioni PS1, applicazioni di sistema, strumenti diagnostici, applicazioni di debug e ambienti runtime.
- Puoi visualizzare un manuale per i giochi PS1 archiviati su [dispositivi esterni](#avvio-di-giochi-ps1-da-smb-e-dispositivi-esterni) che elenca i [tasti di scelta rapida](#avviatore-pop) supportati. Per accedere al manuale, premi **△** su un gioco PS1 evidenziato e seleziona *Manuale*.
- Puoi impostare scorciatoie per un massimo di quattro elementi premendo **△** su un gioco evidenziato e selezionando *Aggiungi a Menu Navigator*. Puoi accedere rapidamente alle scorciatoie premendo **SELECT**.

### Canale Musicale
Il **Canale musicale** ti consente di riprodurre CD audio, ascoltare la musica memorizzata sull'unità interna della tua PS2 e creare playlist personalizzate. La musica può essere copiata direttamente sulla PS2 da un CD audio e installata utilizzando [Music Installer](#installa-musica).

Supporta anche l'esportazione di musica su un registratore MiniDisc compatibile con NetMD. Tuttavia, il supporto MiniDisc è interrotto nella versione corrente di PSBBN Definitive Patch. Se desideri provare la funzionalità MiniDisc, puoi utilizzare una [versione legacy della patch inglese definitiva PSBBN](https://github.com/CosmicScale/PSBBN-Definitive-Project/tree/PSBBN-Definitive-English-Patch).

### Canale del Cinema
Il **Canale film** ti consente di riprodurre i film archiviati nell'unità interna della tua PS2, organizzare i tuoi film e creare playlist. I film possono essere scaricati da diversi [canali online](#canale-internet) e installati utilizzando il [programma di installazione film](#installa-film).

### Canale Fotografico
Il canale foto ti consente di visualizzare le foto archiviate nell'unità interna della PS2 o in un dispositivo USB formattato FAT (chiavetta USB, fotocamera digitale, ecc.). Le foto possono essere importate da dispositivi USB e installate utilizzando [Photo Installer](#installa-foto). Puoi creare album e playlist delle tue foto. Puoi anche scaricare illustrazioni e screenshot del gioco dai [Canali online](#canale-internet).

### Canale Internet
Sul **Canale Internet** puoi accedere agli archivi dei canali online di vari editori, così come apparivano all'inizio degli anni 2000. I canali sono stati tradotti in inglese (lavori in corso). Se hai un'installazione giapponese di PSBBN, avrai accesso alle versioni giapponesi originali. Per visualizzare questi canali online, il tuo sistema PlayStation 2 deve essere connesso a Internet. Sul **Canale Internet** puoi:
- Esplorare i canali online di vari editori di giochi, tra cui Sony, Hudson, EA, Konami, Capcom, Namco, KOEI e Bandai.
- Scarica i trailer di *Metal Gear Solid 3: Subsistence*, *Bomberman Online* e altro ancora. I trailer possono essere scaricati da **Konami Channel**, **BANDAI Entertainment World** e **HUDSON CHANNEL**. I trailer scaricati vengono salvati in un album nel [Canale film](#canale-del-cinema).
- Scarica grafica e screenshot dal canale **PlayStation® Now!**. Le immagini scaricate vengono salvate in un album nel [Canale foto](#canale-fotografico).
- Gioca a numerosi giochi classici dell'archivio Hudson, tra cui *Star Soldier*, *Milon's Secret Castle* e *Nuts & Milk*. È possibile giocare ai giochi selezionando *GIOCA* dal **CANALE HUDSON** Menu Principale.

## HOSDMenu
**HDD-OSD** è il software ufficiale Sony che estende il menu di sistema di PlayStation 2 (OSDSYS) con il supporto del disco rigido, consentendoti di gestire software, salvare dati e avviare giochi e app direttamente dall'HDD tramite Browser 2.0. **HOSDMenu**, scritto da [pcm720](https://github.com/pcm720), patch **HDD-OSD** e aggiunge funzionalità aggiuntive, tra cui:
- Supporto per unità più grandi: **HDD-OSD** era precedentemente limitato a 1 TB
- Avvia le app homebrew direttamente dal menu personalizzato **OSDSYS**
- Avvia [applicazioni compatibili con SAS](#save-application-system-sas) dalle schede di memoria e dall'unità interna nel **Browser 2.0**
- Supporto per l'avvio di applicazioni da dispositivi MMCE, MX4SIO, UDPBD, iLink e dischi rigidi formattati APA ed exFAT
- [Avvia dischi di gioco PS1 e PS2](#avvio-dei-dischi-di-gioco-ps1-e-ps2) con supporto per Game ID, MechaPwn e PS1VmodeNeg integrato
- GSM integrato per giochi e applicazioni su disco
- Supporto per 1080i e 480p
- E altro ancora: consulta il [repository GitHub](https://github.com/pcm720/OSDMenu) per i dettagli completi

Se installato insieme a [PSBBN](#psbbn), può essere avviato dalla [Raccolta di giochi](#collezione-di-giochi), tramite un [scorciatoia in Menu Navigator](#collezione-di-giochi) o tenendo premuto il pulsante × durante l'avvio della console. Se è stato installato solo **HOSDMenu**, si avvierà automaticamente.

Se installato con il [programma di installazione del gioco](#installa-giochi-e-app):
- Tutte le app (massimo 200) verranno visualizzate nel menu **OSDSYS**, consentendo l'accesso e l'avvio rapidi.
- [App e giochi selezionati](#selettore-di-giochi) verranno visualizzati nel **Browser**. Le icone provengono da [HDD-OSD Icon Database](https://github.com/CosmicScale/HDD-OSD-Icon-Database). I giochi verranno visualizzati come icone 3D uniche modellate sulle custodie fisiche dei giochi DVD/CD.
- [Le app compatibili con SAS](#save-application-system-sas) scaricate dall'[Homebrew Store PS2](https://ps2homebrewstore.com/) e i file `ELF` verranno visualizzati anche nel **Browser** rappresentati da icone univoche.

## RiptOPL
[RiptOPL](https://github.com/NathanNeurotic/RiptOPL) è un fork C++/ps2build di Open PS2 Loader per giochi PS2, giochi PS1 e homebrew, con visualizzazioni di libreria flessibili, fonti di archiviazione multiple e selezione core per gioco (OPL, [Neutrino](#neutrino), [Ember](#xyzembrexyz), [POPStarter](#avviatore-pop)).

Con funzionalità avanzate come [RetroAchievements](#retroachievements) e un menu di gioco, **RiptOPL** è la soluzione naturale per **PSBBN Definitive Project**. Serve come backend per avviare i giochi della [Raccolta di giochi](#collezione-di-giochi) e del [Browser](#hosdmenu). Le impostazioni per gioco sono configurate in **RiptOPL** e applicate automaticamente all'avvio dei giochi tramite entrambe le interfacce.

## Nuclei del Caricatore
Durante l'installazione dei giochi, ti verrà data la possibilità di selezionare un **Loader Core** per i giochi PS2. Entrambi i core [OPL](#opl) e [Neutrino](#neutrino) supportano trucchi, hack widescreen e [RetroAchievements](#retroachievements). Tuttavia, ogni core ha i suoi pro e i suoi contro.

### OPL
Il core del caricatore predefinito, consigliato per la maggior parte degli utenti. Offre:
- Un [menu di gioco](#menu-di-gioco) per visualizzare gli obiettivi e ripristinare o spegnere la console.
- Compressione `ZSO`, che ti consente di inserire più giochi sul tuo disco.
- Caricamento del gioco più veloce rispetto a [Neutrino](#neutrino).

### Neutrino
[Neutrino](https://github.com/rickgaiser/neutrino) è un emulatore di dispositivi PS2 piccolo, veloce e modulare, disponibile come alternativa a [OPL](#opl). Dà priorità alla compatibilità del gioco rispetto alle funzionalità aggiuntive e presenta alcune limitazioni:
- Nessun menu di gioco.
- Nessun supporto per la compressione `ZSO` sulle unità locali.
- Nessuna possibilità di resettare o spegnere la console con il controller.
- Caricamento del gioco più lento rispetto a [OPL](#opl).

### XYZ_EMBRE_XYZ
[Ember](https://github.com/Gageformer/Ember) è un emulatore PS1 per PS2. La compatibilità è notevolmente migliorata rispetto a [POPStarter](#avviatore-pop), con molti giochi precedentemente non riproducibili ora funzionanti. Dispone inoltre di un menu di gioco con supporto per lo scambio di dischi e altre funzioni.

**Ember** viene utilizzato come core di caricamento per tutti i giochi PS1 installati sull'unità interna.

### Avviatore POP
**POPS** è un emulatore ufficiale Sony PS1 per PS2, originariamente rilasciato esclusivamente in Giappone come metodo per distribuire giochi PS1 su Internet agli utenti [PSBBN](#psbbn). POPStarter è un launcher homebrew per POPS che gli consente di eseguire giochi PS1 oltre a quelli originariamente distribuiti da Sony.

**POPStarter** viene utilizzato come caricatore per i giochi PS1 installati su [dispositivi esterni](#avvio-di-giochi-ps1-da-smb-e-dispositivi-esterni), come condivisioni SMB, USB e MMCE.

Sono supportate combinazioni di tasti di scelta rapida per lo scambio di dischi e varie altre opzioni:

| Tasto di scelta rapida | Funzione |
|------------------------------|--------------------------------|
| SELECT + START + L1 | Esci dal gioco |
| SELECT + L2 + R2 + ✕ | Ripristino software |
| SELECT + L1 + R2 | Abilita mappatura texture uniforme |
| SELECT + L2 + R1 | Disabilita mappatura texture uniforme |
| SELECT + R1 + R2 | Abilita linee di scansione |
| SELECT + L1 + L2 | Disabilita linee di scansione |
| SELECT + L2 + R2 + △ | Apri il coperchio del CD PlayStation |
| SELECT + L2 + R2 + ↑ | Inserire il disco 1 |
| SELECT + L2 + R2 + → | Inserire il disco 2 |
| SELECT + L2 + R2 + ↓ | Inserire il disco 3 |
| SELECT + L2 + R2 + ← | Inserire il disco 4 |
| SELECT + L2 + R2 + □ | Chiudi il coperchio del CD PlayStation |
| SELECT + START + L1 | Esci dal gioco |

I dettagli sui tasti di scelta rapida sono disponibili anche nel **Manuale** di ogni gioco PS1 installato. Per accedervi, nella **PSBBN [Game Collection](#collezione-di-giochi)**, premi **△** quindi seleziona **Manuale**.

## RetroAchievements
**RetroAchievements** su una vera PlayStation 2 è fornito tramite [RiptOPL](#riptopl) e [xeRAbora](https://github.com/hacan359/xerabora). Se abilitati, i giochi PS2 avviati tramite PSBBN [Game Collection](#collezione-di-giochi), [Browser](#hosdmenu) e [RiptOPL](#riptopl) possono ottenere obiettivi.

RetroAchievements richiede:
- Un account RetroAchievements (iscriviti [qui](https://retroachievements.org/))
- Un adattatore di rete Sony ufficiale
- Una connessione Internet attiva
- Un PC o uno smartphone Android con xeRAbora installato, connesso alla stessa rete della tua PS2

Scarica l'app xeRAbora [qui](https://github.com/hacan359/xerabora/releases) e installala. Avvia l'app, quindi apri la scheda *IMPOSTAZIONI*, accedi utilizzando il tuo account RetroAchievements e incolla la chiave API Web (disponibile nel tuo profilo sul sito web RetroAchievements).

In [RiptOPL](#riptopl), potrebbe essere necessario regolare le impostazioni di rete in modo che corrispondano alla configurazione della rete domestica. Puoi testare la connessione al tuo PC o smartphone premendo △ mentre un gioco PS2 è evidenziato nell'elenco dei giochi, quindi selezionando "Test RetroAchievements PC link".

Se il test ha esito positivo, sei pronto per iniziare a raccogliere obiettivi! Se riscontri problemi, consulta la guida alla risoluzione dei problemi di xeRAbora [qui](#problemi-con-retroachievements).

## Menu di Gioco
Quando utilizzi i core di caricamento [OPL](#opl) o [Ember](#xyzembrexyz), puoi accedere al menu di gioco premendo **L1 + L2 + R1 + R2 + SELECT + START**.

Il menu di gioco ti consente di uscire dal gioco o di spegnere la console. Le opzioni aggiuntive dipendono dal tipo di gioco:
- PS2: Visualizza RetroAchievements.
- PS1: scambia i dischi nei giochi multi-disco.

**NOTA: Se Hai Selezionato [Neutrino](#neutrino) Come Core del Caricatore, il Menu di Gioco Non Sarà Disponibile Durante I Giochi PS2.**

## Schede di Memoria Virtuali
Una **Scheda di Memoria Virtuale (VMC)** ti consente di memorizzare i progressi di gioco sull'unità interna della tua PlayStation 2 anziché su una scheda di memoria standard.

Viene creato un **VMC** per ogni gioco PS1 e, quando esegui il [programma di installazione del gioco](#installa-giochi-e-app), ti verrà data la possibilità di abilitare i **VMC** per tutti i tuoi giochi PS2.

Sia i giochi PS1 che quelli PS2 supportano **Gruppi di VMC**, consentendo ad alcuni giochi di condividere un VMC e accedere ai dati di salvataggio creati da altri titoli. Ad esempio, Psycho Mantis di *Metal Gear Solid* può commentare altri giochi Konami a cui hai giocato e i crediti di *Gran Turismo 3* possono essere trasferiti a *Gran Turismo 4*.

## ID del Gioco
La funzione ID gioco su **Retro GEM**, **MemCard Pro 2** e **SD2PSX** è completamente supportata quando si avviano giochi e app homebrew dalla [Raccolta di giochi](#collezione-di-giochi) e dal [Browser](#hosdmenu), nonché da dischi fisici di giochi PS1 e PS2.

**Retro GEM** è un aggiornamento dell'uscita HDMI da digitale a digitale per più console. **ID gioco Retro GEM** consente la commutazione automatica dei profili di visualizzazione in base al gioco. Puoi scoprire di più sul **Retro GEM** sul [sito web di Pixel FX](https://www.pixelfx.co/hdmi-retro-gem).

**MemCard Pro 2** e **SD2PSX** consentono di archiviare i dati di salvataggio su una scheda SD, supportando più **Schede di Memoria Virtuali (VMC)** e molte altre funzionalità. L'**ID gioco** identifica quale gioco è in esecuzione, consentendo di assegnare a ogni gioco il proprio **VMC** e di passare automaticamente alla scheda corretta quando il gioco viene avviato. Puoi trovare ulteriori informazioni sulla **MemCard Pro 2** sul [sito web di 8BitMods](https://8bitmods.com/accessories/memcard-pro/) e sulla **SD2PSX** sul [sito web di SD2PSX](https://sd2psx.net/)

## Avvio dei Dischi di Gioco PS1 e PS2
Quando esegui [PSBBN](#psbbn) o [HOSDMenu](#hosdmenu), inserisci semplicemente il disco del gioco nell'unità DVD. Il gioco si avvierà e imposterà l'[ID gioco](#id-del-gioco) sia su **Retro GEM** che su **MemCard Pro** o **SD2PSX** di conseguenza.

Anche [MechaPwn](https://github.com/MechaResearch/MechaPwn) è completamente supportato, con l'applicazione automatica del logo PS2 che consente di avviare i dischi importati e master senza saltare il logo PlayStation 2 o incontrare una schermata con il logo danneggiato. Quando si riproducono giochi PS1 importati, la modalità video del driver PlayStation viene regolata, se necessario, per garantire che vengano eseguiti nella modalità video corretta.

## WAvviaELF-R3Z
Un fork di [wLaunchELF](https://github.com/ps2homebrew/wLaunchELF) di [R3Z3N](https://github.com/saildot4k) che include diverse funzionalità avanzate. In particolare, consente di gestire i file sulla partizione exFAT dell'unità interna, una funzionalità non disponibile in altri fork wLaunchELF. Maggiori informazioni sono disponibili [qui](https://github.com/saildot4k/wLaunchELF_R3Z).

## CONFIGURATORE R3
Un'applicazione GUI per la modifica di [OSDMenu](osdmenu-mbr) e altri file di configurazione. Ti consente di modificare le opzioni di avvio, ad esempio assegnare un'app a un pulsante per l'avvio rapido all'avvio, impostare le modalità di visualizzazione per [HOSDMenu](#hosdmenu), abilitare o disabilitare il menu personalizzato [HOSDMenu](#hosdmenu) **OSDSYS** e molto altro.

Puoi trovare tutti i dettagli sulla [pagina GitHub di R3CONFIGURATOR](https://github.com/saildot4k/R3CONFIGURATOR).

## OSDMenu MBR
**OSDMenu MBR** è un componente principale di **PSBBN Definitive Project**. Scritto da [pcm720](https://github.com/pcm720). Questo programma viene eseguito ad ogni avvio del sistema e quando un'applicazione viene avviata da [PSBBN](#psbbn). È un sostituto homebrew del programma MBR originale di Sony. È responsabile dell'inizializzazione dell'hardware, nonché dell'avvio di applicazioni e dischi di gioco.

**OSDMenu MBR** offre molti vantaggi rispetto all'implementazione originale, incluso il supporto per l'avvio di ELF tenendo premuto un pulsante del gamepad all'avvio, patch automatica del logo PS2 all'[avvio di dischi di gioco PS2](#avvio-dei-dischi-di-gioco-ps1-e-ps2), regolazione delle modalità video all'[avvio di dischi di gioco PS1 importati](#avvio-dei-dischi-di-gioco-ps1-e-ps2), [ID gioco visivo](#id-del-gioco) per **Retro GEM**, modifica del sistema impostazioni e avvio di app e giochi homebrew tramite [RiptOPL](#riptopl), [Ember](#xyzembrexyz) e altri caricatori di giochi.

La versione completa di README può essere trovata [qui](https://github.com/pcm720/OSDMenu/blob/main/mbr/README.md).

## APA-Jail
![APA-Jail Tipo-A2](https://github.com/user-attachments/assets/8c83dab7-f49f-4a77-b641-9f63d92c85e7)

**APA-Jail** è un altro componente principale di **PSBBN Definitive Project**. [PSBBN](#psbbn) era originariamente limitato a soli 128 GB di spazio di archiviazione utilizzabile. **APA-Jail** consente poco più di 2 TB.

**APA-Jail**, creato e sviluppato da [Berion](https://www.psx-place.com/resources/authors/berion.1431/), consente alle partizioni APA della PS2 di coesistere con una partizione exFAT. Per [PSBBN](#psbbn), fino a 128 GB dell'unità possono essere riservati per partizioni APA, mentre lo spazio rimanente (fino a 2 TB) è formattato come exFAT. Questa configurazione consente di installare [PSBBN](#psbbn) e [HOSDMenu](#hosdmenu) sulle partizioni APA, mentre i giochi e le app homebrew vengono installati sulla partizione exFAT.

[OSDMenu MBR](#osdmenu-mbr) risiede su una partizione APA speciale. Quando un elemento viene selezionato dalla [Raccolta di giochi](#collezione-di-giochi), [OSDMenu MBR](#osdmenu-mbr) carica giochi e app homebrew dalla partizione exFAT. I giochi PS1 vengono gestiti tramite [Ember](#xyzembrexyz) e i giochi PS2 tramite [RiptOPL](#riptopl).

**Avvertenza: la Creazione Manuale di Nuove Partizioni APA Sull'unità PS2 e il Superamento dello Spazio Allocato per APA Danneggeranno L'unità.**

## Console Precedenti (SCPH-10000–18000) e Slim (SCPH-700xx)
**PSBBN Definitive Project** può essere installato sui modelli PS2 Slim **SCPH-700xx** con un [IDE Resurrector](https://gusse.in/shop/ps2-modding-parts/ide-resurrector-origami-v0-7-flex-cable-for-ps2-slim-spch700xx/) o un mod hardware simile. L'installazione su una scheda SD non è supportata su Windows. Per la compatibilità PSBBN, è necessario utilizzare un adattatore SATA, come [iFlash-Sata v10](https://www.iflash.xyz/store/iflash-sata-v10/).

È inoltre necessario scaricare i [Driver HDD esterni](https://israpps.github.io/FreeMcBoot-Installer/test/8_Downloads.html). Estrai i file e posiziona `hddload.irx`, `dev9.irx` e `atad.irx` nella cartella di sistema appropriata per la tua regione su una **scheda di memoria ufficiale Sony PS2**:

| Regione | Nome cartella |
|----------|-------------- |
| giapponese | SISTEMA BIEXEC |
| Americano | SISTEMA BAEXEC |
| Asiatico | SISTEMA BAEXEC |
| Europeo | SISTEMA BEEXEC |
| Cinese | SISTEMA BCEXEC |

I modelli **da SCPH-10000 a SCPH-18000** con un box HDD esterno ufficiale non hanno la possibilità di avvio automatico senza software aggiuntivo. Per avviare PSBBN, si consiglia di utilizzare il **PlayStation 2 Basic Boot Loader (PS2BBL)**. [Installa PS2BBL come aggiornamento di sistema](https://israpps.github.io/PlayStation2-Basic-BootLoader/Downloads/) sulla scheda di memoria PS2. Nel file di configurazione, imposta `LK_AUTO_E1` su `hdd0:/__system/p2lboot/osdboot.elf`.

# Risoluzione dei Problemi
⚠️ **Problema noto**: l'installazione su **Fedora** è attualmente problematica. Si consiglia di utilizzare una distribuzione **basata su Debian** o **[PSBBN Launcher for Windows](#installazione-su-windows)**.

1. Assicurati di utilizzare la versione più recente del tuo sistema operativo e che tutti gli aggiornamenti disponibili siano installati
2. Utilizza un sistema operativo consigliato. **PSBBN Definitive Project** è stato completamente testato su:
- Debian
- Linux Mint
- Sistema operativo Raspberry Pi
- Windows 10 Home Edition
- Windows 11 Home Edition
- macOS 27

## Problemi Nell'esecuzione dello Script

**Se Ricevi L'errore "Impossibile Creare L'elenco dei Giochi":**

È probabile che il file `ISO`, `ZSO` o `BIN` in fase di elaborazione non sia valido o danneggiato. Rimuovi il file sia dalla cartella locale sul PC che dall'unità PS2, quindi riprova.

Per evitare questo problema, assicurati che l'immagine del tuo gioco sia un dump verificato. Controlla il checksum MD5 o SHA-1 del tuo file `ISO` o `BIN` e conferma che corrisponda alla voce corrispondente su [redump.org](http://redump.org).

**Se Utilizzi [Windows](#installazione-su-windows) e Riscontri Problemi:**

Se il [menu PSBBN Definitive Project](#menu-principale) visualizza quadrati invece del testo o il [menu Selettore gioco](#selettore-di-giochi) non viene visualizzato correttamente, modifica il carattere di PowerShell. Fai clic con il pulsante destro del mouse sulla barra del titolo di PowerShell, apri **Proprietà** e seleziona **Cascadia Mono** (Windows 11) o **MS Gothic** (Windows 10).

Per altri problemi, continua con i passaggi di risoluzione dei problemi riportati di seguito:

1. Apri PowerShell come amministratore ed esegui il comando seguente:
```
wsl --unregister PSBBN
```
2. Scarica l'ultima versione dello script `PSBBN-Launcher-For-Windows.ps1` [qui](https://github.com/CosmicScale/PSBBN-Definitive-Project/releases/download/latest/PSBBN-Launcher-For-Windows.ps1)
3. Assicurati di avere una connessione Internet attiva. Se utilizzi una VPN, prova a disabilitarla
4. Esegui nuovamente lo script `PSBBN-Launcher-For-Windows.ps1`

**Se Utilizzi [MacOS](#installazione-su-macos) e lo Script Si Chiude Prima del Menu:**
`/bin/bash` su macOS è troppo vecchio per questo script. Installa Homebrew bash con `brew install bash` ed esegui nuovamente `./PSBBN-Definitive-Patch.sh`. Se la scrittura di una partizione non riesce, verificare che `e2fsprogs` e `mtools` siano installati e che il prompt dell'amministratore sia stato approvato. Se ciò non risolve il problema, continua con i passaggi seguenti.

**Se Utilizzi [Linux](#installazione-su-linux) o [MacOS](#installazione-su-macos) e Riscontri Problemi:**
1. Elimina la cartella `PSBBN-Definitive-Project`
2. Riavvia il computer
3. Clona nuovamente il repository con il seguente comando:
```
git clone https://github.com/CosmicScale/PSBBN-Definitive-Project.git
```

**Hai Ancora Problemi?**
1. Prova a collegare l'unità PS2 direttamente al PC utilizzando una connessione SATA interna o una porta USB direttamente sulla scheda madre. Evita di utilizzare schede aggiuntive
2. Se utilizzi un adattatore SATA-USB, prova a utilizzare una marca o un modello diverso
3. Se i problemi persistono, prova un'unità diversa

## Problemi Durante L'avvio di PSBBN e HOSDMenu
Quando colleghi l'unità alla console PS2 e la accendi, **[PSBBN o HOSDMenu](#opzioni-di-avvio)** dovrebbe avviarsi automaticamente.

Se la tua console si avvia con l'OSD normale, si blocca o visualizza un errore, dovresti provare quanto segue:
1. Rimuovi tutte le schede di memoria PS2 dalla console
2. Se hai installato [PSBBN](#psbbn), assicurati di utilizzare un **adattatore di rete Sony ufficiale**; PSBBN non supporta adattatori HDD di terze parti
3. Controlla che i connettori sulla console e l'adattatore di rete o HDD siano puliti e privi di polvere/detriti
4. Assicurati che l'adattatore di rete o HDD e l'unità siano collegati saldamente alla console
5. Se utilizzi un mod SATA, assicurati che sia stato installato correttamente
6. Utilizza un'unità diversa e reinstalla [PSBBN](#installa-psbbn-e-hosdmenu) o [HOSDMenu](#installa-solo-hosdmenu)
7. Se sulla tua console è installato un convertitore IDE o un mod SATA, prova a utilizzare un convertitore o un mod diverso
8. Utilizza un adattatore di rete Sony ufficiale diverso o un adattatore HDD di terze parti
9. Utilizza una console PS2 diversa

## I Giochi Non Funzionano
Alcuni giochi potrebbero non avviarsi o presentare problemi di compatibilità. Innanzitutto, assicurati che l'immagine del tuo gioco sia un dump verificato. Controlla il checksum MD5 o SHA-1 del tuo file `ISO` o `BIN` e conferma che corrisponda alla voce corrispondente su [redump.org](http://redump.org).

Per i giochi PS2, prova a disabilitare i cheat e [RetroAchievements](#retroachievements) in [RiptOPL](#riptopl).

Per disabilitare i cheat:
1. Evidenzia il gioco con cui riscontri problemi nell'elenco dei giochi e premi △
2. Seleziona "Impostazioni cheat" e disattiva "PS2RD Cheat Engine"
3. Salva le modifiche

Per disabilitare RetroAchievements:
1. Premi *START* per accedere al menu e seleziona "Impostazioni"
2. Seleziona "Rete" e disattiva la "telemetria RetroAchievements"
3. Salva le modifiche

Se riscontri ancora problemi con giochi PS2 specifici, se hai selezionato **OPL** come core del caricatore, puoi verificare i problemi esistenti o segnalarne uno nuovo [qui](https://github.com/NathanNeurotic/RiptOPL/issues). Se hai selezionato [Neutrino](#neutrino), puoi farlo [qui](https://github.com/rickgaiser/neutrino/issues).

Se riscontri problemi con giochi PS1 specifici, puoi verificare la presenza di problemi esistenti o segnalarne uno nuovo [qui](https://github.com/Gageformer/Ember/issues).

Se tutti i giochi PS1 o PS2 non si avviano, procedi nel seguente modo:

Se i giochi non si avviano dalla [Raccolta di giochi](#collezione-di-giochi) o dal [Browser](#hosdmenu), prova quanto segue:
1. Se disponi di un [chip mod](#problemi-noti), disabilitalo
2. Rimuovi tutte le schede di memoria PS2 dalla console e riprova. Se questo risolve il problema, elimina tutti i file di salvataggio `Your System Configuration` dalle schede di memoria, poiché i dati di configurazione danneggiati possono impedire l'avvio dei giochi
4. Controlla che i connettori sulla console e l'adattatore di rete o HDD siano puliti e privi di polvere o detriti
5. Assicurati che l'adattatore di rete o HDD e l'unità siano collegati saldamente alla console
6. Se utilizzi un mod SATA, assicurati che sia stato installato correttamente

Se i giochi continuano a non avviarsi, prova a caricare i giochi utilizzando [RiptOPL](#riptopl).

Se [RiptOPL](#riptopl) si blocca all'avvio, elimina tutti i file di configurazione RiptOPL esistenti dalle schede di memoria PS2 o dai dispositivi USB collegati. Puoi anche tenere premuto `START` mentre RiptOPL si avvia per ignorare la lettura del file di configurazione.

Per visualizzare l'elenco dei giochi in RiptOPL, regolare le seguenti impostazioni:
1. Impostazioni > Modalità di avvio HDD (APA): Disattivato
2. Impostazioni > Modalità di avvio BDM: Auto
3. Impostazioni > Dispositivi BDM > HDD (GPT/MBR): Attivato
4. Impostazioni > Salva modifiche

Se i giochi non vengono visualizzati nell'elenco dei giochi in [RiptOPL](#riptopl) (dopo aver modificato le impostazioni come descritto sopra), provare quanto segue:
1. Collega l'unità PS2 direttamente al PC utilizzando una connessione SATA interna o un diverso adattatore SATA-USB, quindi reinstalla [PSBBN](#installa-psbbn-e-hosdmenu) o [HOSDMenu](#installa-solo-hosdmenu)
2. Utilizza un'unità diversa e reinstalla [PSBBN](#installa-psbbn-e-hosdmenu) o [HOSDMenu](#installa-solo-hosdmenu)
3. Se sulla tua console è installato un convertitore IDE o un mod SATA, prova a utilizzare un convertitore o un mod diverso
4. Utilizza un adattatore di rete Sony ufficiale diverso o un adattatore HDD di terze parti
5. Utilizza una console PS2 diversa

## Problemi Con RetroAchievements
Non tutti i giochi PS2 sono compatibili con RetroAchievements e alcuni potrebbero bloccarsi quando è abilitato. Se riscontri problemi con un gioco particolare, prova a disabilitare RetroAchievements o a chiudere l'app xeRAbora durante il gioco.

Puoi trovare ulteriori consigli per la risoluzione dei problemi sul sito web xeRAbora [qui](https://github.com/hacan359/xerabora/blob/main/docs/TROUBLESHOOTING.md).

## Problemi Noti
- PSBBN si bloccherà sul logo "PlayStation 2" all'avvio, se viene utilizzato un adattatore HDD di terze parti non ufficiale. **È richiesto un adattatore di rete Sony ufficiale**.
- PSBBN si bloccherà all'avvio di giochi o app se è attivo un chip mod. Per utilizzare PSBBN, i chip mod devono essere disabilitati.
- In PSBBN, lo scambio dei pulsanti × e ○ è supportato solo sui controller DualShock 2
- In PSBBN, i pulsanti multimediali sul telecomando DVD PS2 sono supportati solo sulle console SCPH-5000x con ricevitore IR integrato. Il telecomando può comportarsi in modo irregolare se nessun controller è collegato alla porta controller 1.
- Il supporto MiniDisc è interrotto a partire dalla versione patch 2.10 e successive. Spero di risolvere questo problema in un futuro aggiornamento
- PSBBN utilizza per impostazione predefinita una tastiera su schermo giapponese. È disponibile anche una tastiera inglese americana. Premere ripetutamente SELECT per passare ad esso. A causa di un bug, la barra spaziatrice sulla tastiera inglese americana non funziona. Utilizza invece il pulsante △ sul controller per inserire uno spazio.
- La musica installata con Music Installer è riproducibile solo se scritta nei primi 3 GB della partizione musicale. La musica estratta dai CD audio nel [Canale musicale](#canale-musicale) non viene influenzata e può utilizzare l'intera capacità della partizione.
- PSBBN supporta solo date fino alla fine del 2030. Quando si impostano l'ora e la data, l'anno deve essere impostato sul 2030 o su un valore inferiore.
- Le installazioni giapponesi PSBBN falliranno su unità inferiori a 128 GB
- La partizione exFAT non può superare i 2 TB. Quando si utilizza un'unità più grande, lo spazio rimanente oltre sarà inutilizzabile.
- **wLaunchELF** e altre app native per PS2 potrebbero non riuscire a creare partizioni APA sull'unità PS2. Per evitare il danneggiamento dell'unità, le nuove partizioni APA dovrebbero essere create solo utilizzando la versione di **PFS Shell** inclusa in questo progetto.
- Le partizioni APA non devono essere create oltre lo spazio riservato ad APA durante l'installazione. Ciò sovrascriverà i dati sulla partizione exFAT.
- Istanze in feega in cui parte del testo giapponese non può essere tradotto poiché è codificato in un file crittografato. Il software Atok non è stato tradotto.

## Segnalazione di Problemi
Se hai provato i passaggi pertinenti riportati sopra e il problema persiste, verifica la presenza di un problema esistente o aprine uno nuovo [qui](https://github.com/CosmicScale/PSBBN-Definitive-Project/issues).
Includere tutti i file di registro rilevanti:
- `setup.log`
- `PSBBN-installer.log`
- `hosdmenu.log`
- `game-installer.log`
- `ps2-id.log`
- `ember-id.log`
- `pfs-pops-id.log`
- `extras.log`
- `media.log`

Gli utenti **Linux** possono trovare questi log in `PSBBN-Definitive-Project/logs`. Gli utenti **Windows** possono trovare questi registri nella cartella in cui sono archiviati i giochi e i file multimediali.

# Crediti
**PSBBN Definitive Project - Copyright © 2024-2026 di [CosmicScale](https://github.com/CosmicScale)**
- `PSBBN-Definitive-Patch.sh`, `Setup.sh`, `PSBBN-Installer.sh`, `HOSDMenu-Installer.sh`, `Game-Installer.sh`, `Media-Installer.sh`, `music-installer.py`, `psmbuild.py`, `Extras.sh`, `art_downloader.py`, `list-builder.py`, `list-sorter.py`, `ps2iconmaker.sh`, `AppDB.csv`, `TitlesDB_PS1.csv`, `TitlesDB_PS2.csv`, `ps1_vmc_groups.list`, `POP-game-fixes.list`, `game-selector.py` scritto da [CosmicScale](https://github.com/CosmicScale)
- `game-selector.py` basato su una sceneggiatura scritta da [Luiz Antonio Lazoti](https://github.com/luizoti)
- `PSBBN-Launcher-For-Windows.ps1` scritto da Yornn
- PSBBN icona 3D disegnata da Yornn
- Utilizza il codice APA-Jail dell'[Assistente per la decrittografia HDD PS2](https://www.psx-place.com/resources/ps2-hdd-decryption-helper.1507/) di [Berion](https://www.psx-place.com/members/berion.1431/)
- Contiene il codice da [`list_builder.py`](https://github.com/sync-on-luma/xebplus-neutrino-loader-plugin/blob/main/List%20Builder/list_builder.py) da [XEB+ neutrino Launcher Plugin](https://github.com/sync-on-luma/xebplus-neutrino-loader-plugin) di [sync-on-luma](https://github.com/sync-on-luma)
- Contiene il codice da [`ps2iconmaker.sh`](https://github.com/CosmicScale/HDD-OSD-Icon-Database/issues/1#issuecomment-2852499188) di [Sakitoshi](https://github.com/Sakitoshi)
- Contiene dati dal [OPL-Games-Infos-Database-Project](https://github.com/GDX-X/OPL-Games-Infos-Database-Project) di [GDX-X](https://github.com/GDX-X)
- Contiene dati da [`vmc_groups.list`](https://github.com/sync-on-luma/xebplus-neutrino-loader-plugin/blob/main/List%20Builder/vmc_groups.list) da [XEB+ neutrino Launcher Plugin](https://github.com/sync-on-luma/xebplus-neutrino-loader-plugin) di [sync-on-luma](https://github.com/sync-on-luma)
- PSBBN Team di localizzazione
  - Inglese — [CosmicScale](https://github.com/CosmicScale)
  - Tedesco — [Argo707](https://github.com/Argo707)
  - Italiano — [plamadika](https://github.com/plamadika) e [lcipria](https://github.com/lcipria)
  - Portoghese brasiliano — [Emerson Teles (Emertels)](https://github.com/Emertels)
  - Spagnolo — [Ignacio Trillo (Nacheras)](https://github.com/Nacheras) e [ViZoRRetrogames](https://github.com/ViZoRRetrogames)
  - Francese — [Bistroww](https://github.com/Bistroww) e [iSlickick](https://github.com/iSlickick)
  - Ungherese — [BeLANzO666](https://github.com/BeLANzO666)

**PSBBN Definitive Project Utilizza I Seguenti Strumenti e Applicazioni Homebrew PS2:**
- [PSBBN Art Database](https://github.com/CosmicScale/psbbn-art-database) creato e gestito da [CosmicScale](https://github.com/CosmicScale)
- [HDD-OSD Icon Database](https://github.com/CosmicScale/HDD-OSD-Icon-Database) creato e gestito da [CosmicScale](https://github.com/CosmicScale)
- [open-bn](https://github.com/MatteoTurri/open-bn) di [MatteoTurri](https://github.com/MatteoTurri)
- [Menu OSDM](https://github.com/pcm720/OSDMenu) di [pcm720](https://github.com/pcm720)
- [Checksumer intestazione partizione APA](https://github.com/pink1stools/APA-Partition-Header-Checksumer/) di [Pink1](https://github.com/pink1stools) e [Berion](https://www.psx-place.com/members/berion.1431/). [Porta Linux](https://github.com/bucanero/save-decrypters/tree/master/ps2-apa-header-checksum) di [Bucanero](https://github.com/Bucanero)
- [PFS Shell](https://github.com/AKuHAK/pfsshell/tree/ext2) e [HDL Dump](https://github.com/AKuHAK/hdl-dump/tree/8M) con partizione APA da 8 MB e modifiche EXT2 di [AKuHAK](https://github.com/AKuHAK)
- Fusibile PFS da [PFS Shell](https://github.com/ps2homebrew/pfsshell) di [PS2 Homebrew Projects](https://github.com/ps2homebrew)
- Estrattore PSU da [PSV Save Converter](https://github.com/bucanero/psv-save-converter) di [Bucanero](https://github.com/Bucanero)
- [`ziso.py`](https://github.com/ps2homebrew/Open-PS2-Loader/blob/master/pc/ziso.py) di Virtuous Flame
- [pops2cue](https://github.com/bucanero/pops2cue) di [Bucanero](https://github.com/Bucanero)
- [RiptOPL](https://github.com/NathanNeurotic/RiptOPL) di [NathanNeurotic](https://github.com/NathanNeurotic)
- [xeRAbora](https://github.com/hacan359/xerabora) di [hacan359](https://github.com/hacan359)
- [Neutrino](https://github.com/rickgaiser/neutrino) di [Rick Gaiser](https://github.com/rickgaiser)
- [Ember](https://github.com/Gageformer/Ember) di [Gageformer](https://github.com/Gageformer)
- [wLaunchELF_R3Z](https://github.com/saildot4k/wLaunchELF_R3Z) di [R3Z3N](https://github.com/saildot4k)
- [R3CONFIGURATOR](https://github.com/saildot4k/R3CONFIGURATOR) di [R3Z3N](https://github.com/saildot4k)
- [Open PS2 Loader Hack widescreen](https://github.com/PS2-Widescreen/OPL-Widescreen-Cheats) di [PS2-Widescreen](https://github.com/PS2-Widescreen)
- Grafica del gioco da [OPL Manager](https://oplmanager.com)
- Grafica dell'app da [OPL B-APPS Cover Pack](https://www.psx-place.com/resources/opl-b-apps-cover-pack.1440/) e [OPL Discs & Boxes Pack](https://www.psx-place.com/resources/opl-discs-boxes-pack.1439/) per gentile concessione di [Berion](https://www.psx-place.com/resources/authors/berion.1431/)
- Canali online ospitati e tradotti in inglese da vitas155 su [PSBBN.ru](https://psbbn.ru/), ad eccezione di PlayStation Now! e Konami Channel, tradotti in inglese da [CosmicScale](https://github.com/CosmicScale)

**Librerie e File Binari di Terze Parti:**  
- `vmlinux` **BB Navigator kernel (Linux 2.4.17)** – Codice sorgente disponibile [qui](https://github.com/CosmicScale/PSBBN-Definitive-Patch-Kernel)
- **SQLite v2.8.17** da [sqlite.org](https://www.sqlite.org)
- **mkfs.exfat (exfatprogs 1.2.2)** da [exfatprogs](https://github.com/exfatprogs/exfatprogs)
- `binmerge.py` da [binmerge](https://github.com/putnam/binmerge)

**Tutte le Librerie e le Utilità Sono Open Source e Utilizzate in Conformità Con le Rispettive Licenze.**

**Grazie:**
- [Bucanero](https://github.com/Bucanero) per compilare i binari ARM64
- [Rafael Pazini](https://github.com/rflpazini) e [Claude](https://github.com/claude) per [supporto macOS](https://github.com/CosmicScale/PSBBN-Definitive-Project/commit/5763375718a8996c81e5060b9e17ed03ef27bb67)
- Tutto il [team SAS/UMCS](https://ps2homebrewstore.com/thanks/) per il lavoro in corso sull'[Homebrew Store PS2](https://ps2homebrewstore.com/)

**Ringraziamenti Speciali:**  
- [pcm720](https://github.com/pcm720) per l'applicazione della patch `osdboot.elf` per aggirare il controllo di sicurezza CRC
- [MatteoTurri](https://github.com/MatteoTurri) per aver decompilato `bn`, l'eseguibile principale di PSBBN.
