from pynput import keyboard
import socket

IP_PORTA = ("192.168.0.201", 4908) # IP del robot
BUFFER_SIZE = 4096

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.connect(IP_PORTA)

comandi = ["w", "a", "s", "d", "l", "k"]
tasto_premuto = None

def on_press(key):
    global tasto_premuto

    try:
        c = key.char.lower()
    except AttributeError:
        # print("tasto senza lettera premuto")
        return

    if c in comandi and c != tasto_premuto:
        tasto_premuto = c
        # print(f"{c} premuto")
        s.send(c.encode())

def on_release(key):
    global tasto_premuto

    if key == keyboard.Key.esc:
        return False

    try:
        c = key.char.lower()
    except AttributeError:
        # print("tasto senza lettera rilasciato")
        return

    if c == tasto_premuto:
        # print(f"{c} rilasciato")
        tasto_premuto = None
        s.send("p".encode())


def main():
    username = input("Inserire il nome utente -> ")
    password = input("Inserire la password -> ")

    s.send(f"{username}${password}".encode())
    data = s.recv(BUFFER_SIZE)
    msg = data.decode()
    print(msg)

    if msg == "Accesso negato":
        s.close()
        exit()

    print("\n--------COMANDI--------\n -  W   >>   Avanti  -\n -  S   >>  Indietro -\n -  A   >>  Sinistra -\n -  D   >>   Destra  -\n -  L   >>  Accelera -\n -  K   >>  Rallenta -\n - ESC  >>    Esci   -\n\n")

    with keyboard.Listener(on_press=on_press, on_release=on_release) as listener:
        listener.join()
    
    s.send("EXIT".encode())
    s.close()

if __name__ == "__main__":
    main()
