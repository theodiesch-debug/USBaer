import time
import board
import busio
import digitalio
import adafruit_ssd1306

# ------------------------------------------------------------------
#  USBär - Eingangs-Selbsttest
#  1 = offen (HIGH)   0 = gedrueckt / ON (LOW)
#  Zuordnung 1:1 von der Platine:
#    Taster SW1/2/3 -> GP27 / GP26 / GP22
#    Hauptschalter SW5 -> GP0
#    DIP-Leiste SW4.1-.10 -> GP1,GP2,GP3,GP4,GP5,GP6,GP7,GP8,GP9,GP12
# ------------------------------------------------------------------

# Display U1 (SCL=GP11, SDA=GP10)
i2c = busio.I2C(board.GP11, board.GP10)
oled = adafruit_ssd1306.SSD1306_I2C(128, 64, i2c)

INPUTS = [
    ("SW1 L", board.GP27),   # Taster links
    ("SW2 M", board.GP26),   # Taster mitte
    ("SW3 R", board.GP22),   # Taster rechts
    ("SW5",   board.GP0),    # Hauptschalter
    ("DIP1",  board.GP1),    # SW4.1
    ("DIP2",  board.GP2),    # SW4.2
    ("DIP3",  board.GP3),    # SW4.3
    ("DIP4",  board.GP4),    # SW4.4
    ("DIP5",  board.GP5),    # SW4.5
    ("DIP6",  board.GP6),    # SW4.6
    ("DIP7",  board.GP7),    # SW4.7
    ("DIP8",  board.GP8),    # SW4.8
    ("DIP9",  board.GP9),    # SW4.9
    ("DIP10", board.GP12),   # SW4.10
]

pins = []
for name, pin in INPUTS:
    d = digitalio.DigitalInOut(pin)
    d.direction = digitalio.Direction.INPUT
    d.pull = digitalio.Pull.UP
    pins.append((name, d))

print("Selbsttest gestartet")
print("1 = offen (HIGH)   0 = gedrueckt/ON (LOW)")

prev = [None] * len(pins)

while True:
    vals = [1 if d.value else 0 for _, d in pins]

    for i, (name, _) in enumerate(pins):
        if vals[i] != prev[i]:
            zustand = "gedrueckt/ON" if vals[i] == 0 else "offen"
            print(f"{name:>6}: {zustand}  ({vals[i]})")
            prev[i] = vals[i]

    l, m, r = vals[0], vals[1], vals[2]
    sw5 = vals[3]
    dip = vals[4:]

    oled.fill(0)
    oled.text("Eingangs-Check", 4, 0, 1)
    oled.text("Taster L M R", 0, 12, 1)
    oled.text(f"        {l} {m} {r}", 0, 21, 1)
    oled.text(f"SW5 Haupt: {sw5}", 0, 32, 1)
    oled.text("DIP1-5 :" + "".join(str(x) for x in dip[:5]), 0, 43, 1)
    oled.text("DIP6-10:" + "".join(str(x) for x in dip[5:]), 0, 54, 1)
    oled.show()

    time.sleep(0.08)
