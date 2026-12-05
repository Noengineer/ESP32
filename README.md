# ESP32 – ESP-NOW-Fernbedienung und LoRa-Empfänger

## Funktion

Zwei zusammenpassende Beispiele: Eine Fernbedienung sendet per ESP-NOW
`activate door`/30 oder `activate gate`/17. Der Empfänger gibt dazu einen
350-ms-LOW-Impuls auf GPIO12 bzw. GPIO15 aus. Zusätzlich verarbeitet er
konfigurierbare LoRa-Textbefehle und zeigt Empfangsdaten und RSSI auf dem OLED.
Der LoRa-Teil verwendet direkte Funkpakete, kein LoRaWAN.

## Hardware

| Beispiel | Board und Anschlüsse laut Sketch |
|---|---|
| Sender | LILYGO T-Display S3 mit TFT; Taster GPIO0 und GPIO14, Displayversorgung GPIO15 |
| Empfänger | TTGO LoRa32/Paxcounter mit klassischem ESP32, SX127x und SSD1306-OLED 128×64 |
| LoRa-Anschluss | SCK → GPIO5, MISO → GPIO19, MOSI → GPIO27, CS → GPIO18, RESET → GPIO23, DIO0 → GPIO26 |
| OLED-Anschluss | SDA → GPIO21, SCL → GPIO22, I²C-Adresse `0x3C`, kein Reset-GPIO |
| Schaltausgänge | GPIO12 für Befehl 30, GPIO15 für Befehl 17; passende Relais-Treiberstufe |

Für LoRa eine zur Frequenz passende Antenne verwenden. `BAND` steht im Sketch
auf 866 MHz; Funkmodul und Gegensender müssen zur gewählten Frequenz passen.

## Einrichtung

1. ESP32-Arduino-Core **2.0.17** verwenden. Für den Sender **TFT_eSPI** mit
   T-Display-S3-Konfiguration und **Adafruit GFX** installieren; für den Empfänger
   **LoRa**, **Adafruit GFX** und **Adafruit SSD1306**.
2. `sketches/espnow_sender/espnow_sender.ino` bzw.
   `sketches/espnow_lora_receiver/espnow_lora_receiver.ino` öffnen und das jeweilige
   Board wählen. Jedes Beispiel separat auf sein Board laden.
3. Neben jedem Sketch `device_config.example.h` nach `device_config.h` kopieren.
   Beim Sender `ESP_NOW_RECEIVER_MAC` mit der WLAN-Station-MAC des Empfängers
   ausfüllen. Die Null-MAC lässt ihn ohne Senden einschlafen.
4. Beim Empfänger bei Bedarf `LORA_ACTION_1` für GPIO15 und `LORA_ACTION_2` für
   GPIO12 setzen. Leere Texte deaktivieren diese LoRa-Schaltbefehle. Für ESP-NOW
   müssen beide Geräte denselben Funkkanal und das Format `char[32]` plus `int`
   verwenden; eine Anmeldung an einem WLAN-Router ist dafür nicht nötig.
5. Den seriellen Monitor auf **9600 Baud** stellen. Am Sender wählt GPIO0 den
   Türbefehl und GPIO14 den Torbefehl. Nach dem Senden und Loslassen schläft er;
   für den nächsten Einsatz per RESET starten. Taster-Wakeup ist hier deaktiviert.

## Zweige

`main`, `Receiver---TTGO-PAXCOUNTER-(LORA)` und `Sender---TTGO-T-Display-S3`
enthalten derzeit dieselben beiden Sketches.

## Datenschutz und Änderungen

Persönliche Geräteadressen, alte Zugangsdaten und Fotohintergründe gehören nicht ins Repository. Der TFT-Sender verwendet neutrale Statusanzeigen. Lokale Konfiguration wird durch `.gitignore` ausgeschlossen. Vor einem Commit `python tools/check_privacy.py` ausführen. Die Prüfung deckt häufige Muster ab und ersetzt keine vollständige Sicherheitsprüfung.

Neue Commits trennen Konfigurationsschutz (`fix`), Ordnerstruktur (`refactor`) und Dokumentation (`docs`). Historische Bereinigung ändert Commit-IDs; vorhandene Arbeitskopien erst nach Abstimmung neu klonen oder gezielt umstellen. Private Sicherungen gehören niemals auf GitHub.
