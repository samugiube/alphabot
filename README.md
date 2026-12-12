# AlphaBot 23

Codice: AB23
Host name: AB23

Login:
- Nome: pi
- Password: raspberry

SSID: UAI-FAI-4AROB 2.4Ghz
Password wifi: WiFiDiClasse
IP: cambia sempre (ma sembra essere sempre 192.168.0.201)

### File inutili

`primo_programma.py` è il primo file testato sul robot.
`client_db.py` e `server_db.py` sono serviti a testare la funzione di login.

Andando indietro con i commit si può trovare anche un `comunicazione.md`. Serviva a segnare le modifiche tra una lezione e l'altra, ma ora c'è questo `README.md`, per cui è diventato inutile.

### File utili
`alphabot.db` è il database che contiene username e password per il login sul robot.
`client_pc.py` è il programma che gira sul computer dell'utente, da cui si può accedere al robot e comandarlo.
`libreria.py` è il file che contiene tutte la classe del robot e tutte le su funzioni.
`server_robot.py` è il programma che gira sul robot: riceve i comandi dall'utente, e richiama le funzioni dalla libreria per muoverlo.

### Cosa fa il robot

L'AlphaBot 23 è in grado di muoversi nello spazio, comandato a distanza con i tasti WASD tramite socket TCP. La velocità del robot può essere impostata a distanza con il computer.
Per fare questo, però, è necessario prima fare l'accesso, con nome utente e password.
In più, quando il robot si trova di fronte a un ostacolo, si ferma, e smette di proseguire nella direzione comandata se questo non è rimosso.

### Utilizzo

#### Requisiti
Per utilizzare il robot bisogna avere la scheda micro SD del Raspberry Pi 3 installato sul robot.
In più è necessario scaricare [Raspberry Pi OS Lite](https://downloads.raspberrypi.com/raspios_lite_arm64/images/raspios_lite_arm64-2026-09-15/2026-09-15-raspios-trixie-arm64-lite.img.xz), il sistema operativo del robot, e [Balena Etcher](https://etcher.balena.io/), per poter caricare l'OS sulla scheda.

#### Il sistema operativo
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

Bisogna assicurarsi che il robot possa connettersi alla rete. Per fare questo, connettere un altro computer alla stessa rete.

_Scrivere come ricavare l'indirizzo IP della rete_
