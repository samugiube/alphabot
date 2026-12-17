# AlphaBot 23

L'AlphaBot 23 è in grado di muoversi nello spazio, comandato a distanza con i tasti WASD tramite socket TCP. La velocità del robot può essere impostata a distanza con il computer.
Per fare questo, però, è necessario prima fare l'accesso, con nome utente e password.
In più, quando il robot si trova di fronte a un ostacolo, si ferma, e smette di proseguire nella direzione comandata se questo non è rimosso.

## File inutili

`primo_programma.py` è il primo file testato sul robot.
`client_db.py` e `server_db.py` sono serviti a testare la funzione di login.

Andando indietro con i commit si può trovare anche un `comunicazione.md`. Serviva a segnare le modifiche tra una lezione e l'altra, ma ora c'è questo `README.md`, per cui è diventato inutile.

## File utili
`alphabot.db` è il database che contiene username e password per il login sul robot.
`client_pc.py` è il programma che gira sul computer dell'utente, da cui si può accedere al robot e comandarlo.
`libreria.py` è il file che contiene tutte la classe del robot e tutte le su funzioni.
`server_robot.py` è il programma che gira sul robot: riceve i comandi dall'utente, e richiama le funzioni dalla libreria per muoverlo.

## Utilizzo

### Requisiti
Per utilizzare il robot bisogna avere la scheda micro SD del Raspberry Pi 3 installato sul robot.
In più è necessario scaricare [Raspberry Pi OS Lite](https://downloads.raspberrypi.com/raspios_lite_arm64/images/raspios_lite_arm64-2026-09-15/2026-09-15-raspios-trixie-arm64-lite.img.xz), il sistema operativo del robot, e [Balena Etcher](https://etcher.balena.io/), per poter caricare l'OS sulla scheda.

### Il sistema operativo
Infilare la micro SD nel computer, e aprire Balena Etcher.
Cliccare su **Flash from file**, e selezionare il file del sistema operativo appena scaricato.
Cliccare su **Select target**, e selezionare la scheda inserita.

**ATTENZIONE: VERIFICARE DI STARE SCEGLIENDO IL DISPOSITIVO CORRETTO, PERCHÉ IL PROCESSO RIMUOVE TUTTI I FILE PRESENTI SULLA SCHEDA.**

Cliccare su **Flash!**: il sistema operativo verrà installato sulla scheda.

#### Set up del sistema operativo
Per questa sezione abbiamo utilizzato una tastiera di Raspberry con computer integrato. Sono sicuro che ci sia un altro modo per farlo, ma non ne ho idea.

Dopo avere infilato la schedina appena flashata nella tastiera, collegarla a uno schermo con un cavo HDMI. Se l'installazione è avvenuta correttamente, dovrebbe comparire una serie di `[OK]`. Se ciò non dovesse accadere, occorre ri-flashare la micro SD.

Selezionare il layout corretto della tastiera. Verrà richiesto di creare un nome utente (nel nostro caso, **pi**) e una password. Dopo averli inseriti, premere Invio: lo schermo dovrebbe diventare nero. È normale, il sistema si sta riavviando.

Quando viene richiesto, fare il login con i dati appena inseriti.

Digitare `sudo raspi-config`, e premere Invio. Inserire la password. Invio. Si apre la schermata di configurazione.

Usando le freccette e il tasto Invio, andare su **System Option**, e poi **Wireless LAN**, e infine **Italia**. Inserire il SSID (ovvero il nome) della rete da usare con il robot, e la password della rete. **Controllare di scrivere tutto correttamente**. Premere Invio. Sempre in System Option, impostare il **Host Name** (nel nostro caso, **AB23**).

Spostarsi su **Interface Option**, e attivare i servizi **I2C** e **SSH**.

Premere invio. Dovrebbe partire un altro riavvio. Rifare il login.

Bisogna assicurarsi che il robot possa connettersi alla rete. Per fare questo, connettere un altro computer alla stessa rete, e cercare l'indirizzo IP.

**Su Windows**
Aprire il prompt dei comandi (tasto Windows, digitare `cmd`, e premere invio), digitare `ipconfig`, e premere invio. Nella sezione `Scheda LAN wireless Wi-Fi`, cercare la riga `Indirizzo IPv4`.

**Su Linux**
Aprire il terminale (`ctrl + alt + T`), digitare `ifconfig`, e premere invio. Nella sezione che comincia con `wlo1`, cercare la riga `inet`.

Ci saranno quattro numeri divisi da tre punti (esempio, `192.168.1.202`): quello è il tuo indirizzo IP.

Di nuovo sulla tastiera-computer, digitare `ping <IP di rete>`, seguito dall'indirizzo IP appena trovato, **sostituendo il quarto numero con un 1** (nel nostro esempio, `192.168.1.1`). Dovrebbe comparire una serie di righe, una alla volta. Se non dovesse accadere, rifare l'impostazione della rete. Altrimenti, premere `ctrl + C`, scrivere `sudo shutdown now`, inserire di nuovo la password dell'utente.

Ora il sistema operativo dell'Alphabot è configurato correttamente: reinserire la scheda micro SD nel robot. Siamo pronti per programmare!

### Inviare i programmi al robot
Dopo avere scaricato i file essenziali, bisogna inviare i file `server_robot.py`, `alphabot.db`, e `libreria.py` al robot. Per fare questo, è necessario accendere il robot, e connettere il proprio computer alla sua stessa rete (lui si connette in automatico, se le pile sono cariche).

**Su Windows**
Scaricare e installare [WinSCP](https://winscp.net/eng/download.php). Una volta aperto, inserire **SCP** nella sezione 'Protocollo', e riempire gli altri spazi con i dati stabiliti nella configurazione del sistema operativo.
> Consigliamo di premere su **Salva**, in modo da rendere più facile l'accesso dalle volte successive.

Cliccare su Accedi.

**Su Linux**
*(o, per lo meno, Linux Mint)*
Aprire una schermata di Esplora File, fare doppio clic sulla barra delle cartelle in alto, digitare `sftp://<nome utente, es. 'pi'>@<indirizzo IP del robot ¹>`, e premere invio. Inserire la password del robot. Si apre la cartella `home` del sistema operativo del robot.
> ¹ per trovare l'indirizzo IP del robot, seguire i passi riportati dopo per connettersi tramite SSH, e digitare `ifconfig` nel terminale del robot.

Così facendo, è possibile copiare e incollare i file dal proprio computer al robot.

### Comandare il robot
Per fare questo è necessario avviare i file dal robot. Aprire una schermata di Powershell (su Windows) o un terminale (su Linux), e digitare `ssh <nome utente>@<nome host>.local`. Se tutto va bene, verrà richiesta la password: inserirla. Ora si è può comandare il robot.

Digitare `ls -a`, e premere invio. Se i file non compaiono nel risultato del comando, digitare `cd ./`, premere TAB e seguire i consigli del terminale per raggiungere la cartella giusta.

Digitare `python server_robot.py`, e premere invio. Se tutto va bene, dovrebbe comparire la scritta `ROBOT in attesa di connessioni....`.

Ora bisogna far partire il file `client_pc.py` dal computer. Aprire un'altra schermata di prompt di comandi nella cartella che contiene il programma, e digitare `python client_pc.py` (o `python3`, se si usa Linux), e premere invio. Dovrebbe comparire una tabella che contiene i comandi, mentre dal lato del robot ci dovrebbe essere la scritta `Il robot è pronto a ricevere i comandi`.

Da qui è possibile comandare il robot dal computer premendo WASD. Se si vuole terminare il programma, premere ESC. Sia il programma del robot che quello del computer verranno chiusi in automatico.

## Modifica
Per ora non c'è una licenza sulla repository, quindi tutto quello che è contenuto qui dentro è modificabile a piacere. E con ciò intendo: se siete in grado di capire il nostro programma al punto da scriverci sopra, siete liberi di farlo. Buona fortuna!

## Buon divertimento!
