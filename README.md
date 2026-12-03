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

L'AlphaBot 23 è in grado di muoversi nello spazio, comandato a distanza con i tasti WASD tramite socket TCP.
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
