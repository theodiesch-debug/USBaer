import board
import time
import digitalio


# ==================================================================
#  USBaer - Anschluss-Check (nur Konsole, kein OLED, kein HID)
#  1 = offen (HIGH)    0 = gedrueckt/ON (LOW)
#  Zuordnung 1:1 von der Platine
# ==================================================================

#Button Links setup
button_links = digitalio.DigitalInOut(board.GP27)
button_links.direction = digitalio.Direction.INPUT
button_links.pull = digitalio.Pull.UP

#Button Rechts setup
button_rechts = digitalio.DigitalInOut(board.GP22)
button_rechts.direction = digitalio.Direction.INPUT
button_rechts.pull = digitalio.Pull.UP

#Button Mitte setup
button_mitte = digitalio.DigitalInOut(board.GP26)
button_mitte.direction = digitalio.Direction.INPUT
button_mitte.pull = digitalio.Pull.UP

#Hauptschalter setup
hauptschalter = digitalio.DigitalInOut(board.GP0)
hauptschalter.direction = digitalio.Direction.INPUT
hauptschalter.pull = digitalio.Pull.UP

#DIP-Schalter SW4.1 - SW4.10  ->  GP1..GP9, GP12
payload1gp1 = digitalio.DigitalInOut(board.GP1)
payload1gp1.direction = digitalio.Direction.INPUT
payload1gp1.pull = digitalio.Pull.UP

payload2gp2 = digitalio.DigitalInOut(board.GP2)
payload2gp2.direction = digitalio.Direction.INPUT
payload2gp2.pull = digitalio.Pull.UP

payload3gp3 = digitalio.DigitalInOut(board.GP3)
payload3gp3.direction = digitalio.Direction.INPUT
payload3gp3.pull = digitalio.Pull.UP

payload4gp4 = digitalio.DigitalInOut(board.GP4)
payload4gp4.direction = digitalio.Direction.INPUT
payload4gp4.pull = digitalio.Pull.UP

payload5gp5 = digitalio.DigitalInOut(board.GP5)
payload5gp5.direction = digitalio.Direction.INPUT
payload5gp5.pull = digitalio.Pull.UP

payload6gp6 = digitalio.DigitalInOut(board.GP6)
payload6gp6.direction = digitalio.Direction.INPUT
payload6gp6.pull = digitalio.Pull.UP

payload7gp7 = digitalio.DigitalInOut(board.GP7)
payload7gp7.direction = digitalio.Direction.INPUT
payload7gp7.pull = digitalio.Pull.UP

payload8gp8 = digitalio.DigitalInOut(board.GP8)
payload8gp8.direction = digitalio.Direction.INPUT
payload8gp8.pull = digitalio.Pull.UP

payload9gp9 = digitalio.DigitalInOut(board.GP9)
payload9gp9.direction = digitalio.Direction.INPUT
payload9gp9.pull = digitalio.Pull.UP

payload10gp12 = digitalio.DigitalInOut(board.GP12)
payload10gp12.direction = digitalio.Direction.INPUT
payload10gp12.pull = digitalio.Pull.UP


#Anschluss-Tabelle fuer die Ausgabe
eingaenge = [
    ("Button Links   GP27", button_links),
    ("Button Rechts  GP22", button_rechts),
    ("Button Mitte   GP26", button_mitte),
    ("Hauptschalter  GP0 ", hauptschalter),
    ("DIP1  SW4.1    GP1 ", payload1gp1),
    ("DIP2  SW4.2    GP2 ", payload2gp2),
    ("DIP3  SW4.3    GP3 ", payload3gp3),
    ("DIP4  SW4.4    GP4 ", payload4gp4),
    ("DIP5  SW4.5    GP5 ", payload5gp5),
    ("DIP6  SW4.6    GP6 ", payload6gp6),
    ("DIP7  SW4.7    GP7 ", payload7gp7),
    ("DIP8  SW4.8    GP8 ", payload8gp8),
    ("DIP9  SW4.9    GP9 ", payload9gp9),
    ("DIP10 SW4.10   GP12", payload10gp12),
]


def zustand(wert):
    return "gedrueckt/ON" if not wert else "offen"


#Anschluss-Check
print("USBaer - Anschluss-Check")
print("1 = offen   0 = gedrueckt/ON")
print("-" * 40)

letzter = [None] * len(eingaenge)
while True:
    for i in range(len(eingaenge)):
        name = eingaenge[i][0]
        wert = eingaenge[i][1].value
        if wert != letzter[i]:
            letzter[i] = wert
            print("%s : %s (%d)" % (name, zustand(wert), 0 if not wert else 1))
    time.sleep(0.02)
