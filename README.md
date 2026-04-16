# PicoServo — WiFi Servo Control for Raspberry Pi Pico W

Control a continuous-rotation servo motor over WiFi using a Raspberry Pi Pico W running MicroPython. The Pico creates its own WiFi access point — connect from any phone or laptop and use the built-in web interface to drive the servo forward, reverse, or stop, with adjustable speed.

---

## Hardware Requirements

| Component | Details |
|---|---|
| **Raspberry Pi Pico W** | Must be the **W** variant (has WiFi). A standard Pico will not work. |
| **Continuous-rotation servo** | Connected to **GPIO 15** (any standard 5V hobby servo with continuous rotation) |
| **Limit switch** (optional) | Connected to **GPIO 18** — automatically stops the servo when pressed |
| **3 push buttons** (optional) | Connected to **GPIO 2, 3, 4** — physical Forward, Reverse, and Stop buttons |
| **USB cable** | Micro-USB, for connecting the Pico W to your computer |

### Wiring

```
Pico W GPIO 15  ──►  Servo signal wire (usually orange/white)
Pico W GND      ──►  Servo ground (usually brown/black)
Pico W VBUS (5V)──►  Servo power (usually red)

Pico W GPIO 18  ──►  Limit switch (one leg)
Pico W GND      ──►  Limit switch (other leg)

Pico W GPIO 2   ──►  Forward button (one leg)
Pico W GND      ──►  Forward button (other leg)

Pico W GPIO 3   ──►  Reverse button (one leg)
Pico W GND      ──►  Reverse button (other leg)

Pico W GPIO 4   ──►  Stop button (one leg)
Pico W GND      ──►  Stop button (other leg)
```

> **Note:** GPIO 18, 2, 3, and 4 use internal pull-up resistors, so no external resistors are needed for the limit switch or buttons.

---

## Step 1: Download MicroPython for the Pico W

1. Go to the official MicroPython downloads page:
   **https://micropython.org/download/RPI_PICO2_W/**
   - For the original Pico W (RP2040), use: **https://micropython.org/download/RPI_PICO_W/**
2. Under **Releases**, download the latest `.uf2` file (e.g. `RPI_PICO_W-v1.xx.x.uf2`).
3. Save it somewhere easy to find (e.g. your Desktop or Downloads folder).

---

## Step 2: Flash MicroPython onto the Pico W

1. **Unplug** the Pico W from USB if it is connected.
2. **Hold down the BOOTSEL button** on the Pico W (the small white button on the board).
3. **While holding BOOTSEL**, plug the Pico W into your computer via USB.
4. **Release BOOTSEL** after plugging in. The Pico will appear as a USB drive named **RPI-RP2** (like a flash drive).
5. **Drag and drop** the `.uf2` file you downloaded onto the **RPI-RP2** drive.
6. The Pico will automatically reboot and the USB drive will disappear — this is normal. MicroPython is now installed.

> **Tip:** If the RPI-RP2 drive does not appear, make sure you are holding BOOTSEL *before* plugging in the cable.

---

## Step 3: Install Thonny (Recommended for Beginners)

Thonny is the easiest way to copy files to the Pico W.

1. Download Thonny from **https://thonny.org**
2. Install and open it.
3. Go to **Tools → Options → Interpreter**.
4. Select **MicroPython (Raspberry Pi Pico)** from the dropdown.
5. Select the correct USB/serial port (it usually auto-detects).
6. Click **OK**.

You should see the MicroPython REPL prompt (`>>>`) in the bottom panel — this means you are connected.

---

## Step 4: Upload the Project Files to the Pico W

You need to copy **four files** from this repository onto the Pico W's internal filesystem:

| File | Purpose |
|---|---|
| `main.py` | Entry point — sets up WiFi AP and starts the server |
| `servo.py` | Servo motor control (PWM, speed, limit switch) |
| `web_server.py` | Web interface and HTTP server |
| `buttons.py` | Physical button input (Forward, Reverse, Stop) |

> `boot.py` is optional — MicroPython creates one by default. You can skip it.

### Using Thonny

1. In Thonny, go to **View → Files** to open the file browser panel.
2. In the **top panel** (your computer), navigate to the folder where you cloned/downloaded this repository.
3. For each of the four files (`main.py`, `servo.py`, `web_server.py`, `buttons.py`):
   - **Right-click** the file in the top panel.
   - Select **"Upload to /"**.
4. You should now see all three files listed in the **bottom panel** (Pico W filesystem).

### Using the MicroPico VS Code Extension (Alternative)

If you prefer VS Code:

1. Install the **MicroPico** extension (`paulober.pico-w-go`) in VS Code.
2. Open this project folder in VS Code.
3. Connect the Pico W via USB.
4. Open the Command Palette (`Cmd+Shift+P` / `Ctrl+Shift+P`) and run:
   **MicroPico: Upload project to Pico**
5. This uploads all project files to the Pico W at once.

### Using mpremote (Command Line)

If you prefer the terminal:

```bash
# Install mpremote (once)
pip install mpremote

# Copy the four files to the Pico W root
mpremote cp main.py :main.py
mpremote cp servo.py :servo.py
mpremote cp web_server.py :web_server.py
mpremote cp buttons.py :buttons.py
```

---

## Step 5: Run It

1. After uploading the files, **unplug** the Pico W from your computer.
2. **Plug it back in** to any USB power source (computer, power bank, wall adapter). The code runs automatically on boot.
3. Wait a few seconds for it to start up.

Alternatively, in Thonny or MicroPico, click the **Run / Reset** button while connected to restart the board without unplugging.

---

## Step 6: Connect and Control

1. On your phone or laptop, open **WiFi settings**.
2. Connect to the network named **`PicoServo`** (open network, no password).
3. Open a browser and go to: **http://192.168.4.1**
4. You will see the control interface with:
   - **Forward** / **Reverse** / **Stop** buttons
   - A **speed slider** (0–100%)

That's it — tap the buttons to control the servo.

---

## Physical Buttons (Optional)

You can wire three push buttons directly to the Pico W for hands-free control without needing the web interface.

| Button | GPIO | Function |
|---|---|---|
| Forward | 2 | Spins the servo forward at 75% speed |
| Reverse | 3 | Spins the servo in reverse at 75% speed |
| Stop | 4 | Stops the servo |

Each button connects between its GPIO pin and GND. The internal pull-up resistors are enabled automatically — no external resistors needed.

The default button speed (75%) can be changed by editing the `BUTTON_SPEED` constant at the top of `buttons.py`.

The buttons work simultaneously with the web interface — you can use either or both at the same time.

---

## Troubleshooting

| Problem | Solution |
|---|---|
| RPI-RP2 drive doesn't appear | Make sure you hold BOOTSEL *before* plugging in USB |
| Thonny can't find the Pico | Check the interpreter is set to "MicroPython (Raspberry Pi Pico)" and the correct serial port is selected |
| WiFi network "PicoServo" doesn't appear | Make sure all three files are on the Pico. Open Thonny and check the REPL for error messages |
| Web page doesn't load | Make sure you're connected to the PicoServo WiFi, then try http://192.168.4.1 |
| Servo doesn't move | Check wiring — signal on GPIO 15, power on VBUS, ground on GND |
| Servo stops unexpectedly | The limit switch on GPIO 18 may be triggered. Check its wiring/position |
| Buttons don't respond | Check wiring — each button should connect its GPIO pin to GND. Make sure `buttons.py` is uploaded to the Pico |

---

## Project Structure

```
├── main.py          # Starts WiFi access point + web server
├── servo.py         # Servo class (PWM control, limit switch interrupt)
├── web_server.py    # HTTP server with embedded HTML/CSS/JS interface
├── buttons.py       # Physical button input (Forward, Reverse, Stop IRQs)
└── boot.py          # MicroPython boot script (runs before main.py)
```

## Pin Reference

| GPIO | Function |
|---|---|
| **2** | Forward button input (internal pull-up) |
| **3** | Reverse button input (internal pull-up) |
| **4** | Stop button input (internal pull-up) |
| **15** | Servo PWM signal |
| **18** | Limit switch input (internal pull-up) |

---

# Navod v cestine

# PicoServo — WiFi ovladani serva pro Raspberry Pi Pico W

Ovladejte servo s plynulou rotaci pres WiFi pomoci Raspberry Pi Pico W s MicroPythonem. Pico si vytvori vlastni WiFi pristupovy bod — pripojte se z telefonu nebo notebooku a pouzijte vestavene webove rozhrani k ovladani serva dopredu, dozadu nebo k zastaveni, s nastavitelnou rychlosti.

---

## Pozadavky na hardware

| Komponenta | Podrobnosti |
|---|---|
| **Raspberry Pi Pico W** | Musi byt varianta **W** (ma WiFi). Bezny Pico nebude fungovat. |
| **Servo s plynulou rotaci** | Pripojene na **GPIO 15** (jakekoli standardni 5V hobby servo s plynulou rotaci) |
| **Koncovy spinac** (volitelne) | Pripojeny na **GPIO 18** — automaticky zastavi servo pri stisknuti |
| **3 tlacitka** (volitelne) | Pripojena na **GPIO 2, 3, 4** — fyzicka tlacitka Dopredu, Dozadu a Stop |
| **USB kabel** | Micro-USB, pro pripojeni Pico W k pocitaci |

### Zapojeni

```
Pico W GPIO 15  ──►  Signalovy vodic serva (obvykle oranzovy/bily)
Pico W GND      ──►  Uzemneni serva (obvykle hnedy/cerny)
Pico W VBUS (5V)──►  Napajeni serva (obvykle cerveny)

Pico W GPIO 18  ──►  Koncovy spinac (jedna nozicka) - pokud ho pouzivame
Pico W GND      ──►  Koncovy spinac (druha nozicka) - pokud ho pouzivame

Pico W GPIO 2   ──►  Tlacitko Dopredu (jedna nozicka)
Pico W GND      ──►  Tlacitko Dopredu (druha nozicka)

Pico W GPIO 3   ──►  Tlacitko Dozadu (jedna nozicka)
Pico W GND      ──►  Tlacitko Dozadu (druha nozicka)

Pico W GPIO 4   ──►  Tlacitko Stop (jedna nozicka)
Pico W GND      ──►  Tlacitko Stop (druha nozicka)
```

> **Poznamka:** GPIO 18, 2, 3 a 4 pouzivaji interni pull-up rezistory, takze pro koncovy spinac ani tlacitka neni potreba externi rezistor.

---

## Krok 1: Stahnete MicroPython pro Pico W

1. Prejdete na oficalni stranku ke stazeni MicroPythonu:
   **https://micropython.org/download/RPI_PICO2_W/**
   - Pro originalni Pico W (RP2040) pouzijte: **https://micropython.org/download/RPI_PICO_W/**
2. V sekci **Releases** stahnete nejnovejsi soubor `.uf2` (napr. `RPI_PICO_W-v1.xx.x.uf2`).
3. Ulozte ho nekam, kde ho snadno najdete (napr. na Plochu nebo do slozky Stahovani).

---

## Krok 2: Nahrajte MicroPython na Pico W

1. **Odpojte** Pico W z USB, pokud je pripojene.
2. **Podrzte tlacitko BOOTSEL** na Pico W (male bile tlacitko na desce).
3. **Behem drzeni BOOTSEL** pripojte Pico W k pocitaci pres USB.
4. **Uvolnete BOOTSEL** po pripojeni. Pico se objevi jako USB disk s nazvem **RPI-RP2** (jako flash disk).
5. **Pretahnete** stazeny soubor `.uf2` na disk **RPI-RP2**.
6. Pico se automaticky restartuje a USB disk zmizi — to je normalni. MicroPython je nyni nainstalovany.

> **Tip:** Pokud se disk RPI-RP2 nezobrazi, ujistete se, ze drzite BOOTSEL *pred* pripojenim kabelu.

---

## Krok 3: Nainstalujte Thonny (Doporuceno pro zacatecniky)

Thonny je nejjednodussi zpusob, jak kopirovat soubory na Pico W.

1. Stahnete Thonny z **https://thonny.org**
2. Nainstalujte a otevrete ho.
3. Prejdete do **Tools → Options → Interpreter**.
4. Z rozbalovaci nabidky vyberte **MicroPython (Raspberry Pi Pico)**.
5. Vyberte spravny USB/seriovy port (obvykle se detekuje automaticky).
6. Kliknete na **OK**.

Ve spodnim panelu byste meli videt vyzvu MicroPython REPL (`>>>`) — to znamena, ze jste pripojeni.

---

## Krok 4: Nahrajte soubory projektu na Pico W

Na interni souborovy system Pico W musite zkopirovat **ctyri soubory** z tohoto repozitare:

| Soubor | Ucel |
|---|---|
| `main.py` | Vstupni bod — nastavi WiFi AP a spusti server |
| `servo.py` | Ovladani serva (PWM, rychlost, koncovy spinac) |
| `web_server.py` | Webove rozhrani a HTTP server |
| `buttons.py` | Fyzicka tlacitka (Dopredu, Dozadu, Stop) |

> `boot.py` je volitelny — MicroPython si ho vytvori automaticky. Muzete ho preskocit.

### Pomoci Thonny

1. V Thonny prejdete do **View → Files** pro otevreni panelu prohlizece souboru.
2. V **hornim panelu** (vas pocitac) prejdete do slozky, kam jste naklonovali/stahli tento repozitar.
3. Pro kazdy ze ctyr souboru (`main.py`, `servo.py`, `web_server.py`, `buttons.py`):
   - **Kliknete pravym tlacitkem** na soubor v hornim panelu.
   - Vyberte **"Upload to /"**.
4. Vsechny tri soubory byste nyni meli videt ve **spodnim panelu** (souborovy system Pico W).

### Pomoci rozsireni MicroPico pro VS Code (Alternativa)

Pokud preferujete VS Code:

1. Nainstalujte rozsireni **MicroPico** (`paulober.pico-w-go`) ve VS Code.
2. Otevrete slozku tohoto projektu ve VS Code.
3. Pripojte Pico W pres USB.
4. Otevrete Paletu prikazu (`Cmd+Shift+P` / `Ctrl+Shift+P`) a spustte:
   **MicroPico: Upload project to Pico**
5. Toto nahraje vsechny soubory projektu na Pico W najednou.

### Pomoci mpremote (Prikazovy radek)

Pokud preferujete terminal:

```bash
# Nainstalujte mpremote (jednou)
pip install mpremote

# Zkopirujte ctyri soubory do korenoveho adresare Pico W
mpremote cp main.py :main.py
mpremote cp servo.py :servo.py
mpremote cp web_server.py :web_server.py
mpremote cp buttons.py :buttons.py
```

---

## Krok 5: Spustte to

1. Po nahrani souboru **odpojte** Pico W od pocitace.
2. **Znovu ho pripojte** k jakemukoli zdroji napajeni USB (pocitac, powerbanka, nabijecka). Kod se spusti automaticky po zapnuti.
3. Pockejte par sekund, nez se spusti.

Pripadne v Thonny nebo MicroPico kliknete na tlacitko **Run / Reset** pro restart desky bez odpojovani.

---

## Krok 6: Pripojte se a ovladejte

1. Na telefonu nebo notebooku otevrete **nastaveni WiFi**.
2. Pripojte se k siti s nazvem **`PicoServo`** (otevrena sit, bez hesla).
3. Otevrete prohlizec a prejdete na: **http://192.168.4.1**
4. Uvidite ovladaci rozhrani s:
   - Tlacitky **Dopredu** / **Dozadu** / **Stop**
   - **Posuvnikem rychlosti** (0–100 %)

To je vse — klepnutim na tlacitka ovladejte servo.

---

## Fyzicka tlacitka (volitelne)

K Pico W muzete pripojit tri tlacitka pro ovladani bez nutnosti pouzivat webove rozhrani.

| Tlacitko | GPIO | Funkce |
|---|---|---|
| Dopredu | 2 | Roztoci servo dopredu na 75% rychlosti |
| Dozadu | 3 | Roztoci servo dozadu na 75% rychlosti |
| Stop | 4 | Zastavi servo |

Kazde tlacitko se pripoji mezi svuj GPIO pin a GND. Interni pull-up rezistory se aktivuji automaticky — externi rezistory nejsou potreba.

Vychozi rychlost tlacitek (75%) lze zmenit upravou konstanty `BUTTON_SPEED` na zacatku souboru `buttons.py`.

Tlacitka funguji soucasne s webovym rozhranim — muzete pouzivat oboji zaroven.

---

## Reseni problemu

| Problem | Reseni |
|---|---|
| Disk RPI-RP2 se nezobrazi | Ujistete se, ze drzite BOOTSEL *pred* pripojenim USB |
| Thonny nemuze najit Pico | Zkontrolujte, ze je interpret nastaven na "MicroPython (Raspberry Pi Pico)" a ze je vybran spravny seriovy port |
| WiFi sit "PicoServo" se nezobrazi | Ujistete se, ze jsou na Picu vsechny tri soubory. Otevrete Thonny a zkontrolujte chybove hlasky v REPL |
| Webova stranka se nenacte | Ujistete se, ze jste pripojeni k WiFi PicoServo, a zkuste http://192.168.4.1 |
| Servo se nehybe | Zkontrolujte zapojeni — signal na GPIO 15, napajeni na VBUS, uzemneni na GND |
| Servo se neocekavane zastavi | Koncovy spinac na GPIO 18 muze byt aktivovan. Zkontrolujte jeho zapojeni/pozici |
| Tlacitka nereaguji | Zkontrolujte zapojeni — kazde tlacitko by melo spojovat svuj GPIO pin s GND. Ujistete se, ze je `buttons.py` nahran na Pico |

---

## Struktura projektu

```
├── main.py          # Spusti WiFi pristupovy bod + webovy server
├── servo.py         # Trida Servo (PWM ovladani, preruseni koncoveho spinace)
├── web_server.py    # HTTP server s vestavenym HTML/CSS/JS rozhranim
├── buttons.py       # Fyzicka tlacitka (preruseni Dopredu, Dozadu, Stop)
└── boot.py          # Startovaci skript MicroPythonu (spusti se pred main.py)
```

## Referencni tabulka pinu

| GPIO | Funkce |
|---|---|
| **2** | Vstup tlacitka Dopredu (interni pull-up) |
| **3** | Vstup tlacitka Dozadu (interni pull-up) |
| **4** | Vstup tlacitka Stop (interni pull-up) |
| **15** | PWM signal serva |
| **18** | Vstup koncoveho spinace (interni pull-up) |
