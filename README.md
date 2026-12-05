# ESP32

ESP-NOW-Sender und kombinierter ESP-NOW/LoRa-Empfänger.

## Beispiele in diesem Zweig

- `sketches/espnow_lora_receiver/espnow_lora_receiver.ino`
- `sketches/espnow_sender/espnow_sender.ino`

## Einrichtung

1. Den gewünschten Sketch unter `sketches/` öffnen. Ordner- und Sketchname passen zusammen.
2. Benötigte Bibliotheken installieren: ESP32-Arduino-Core 2.0.17 für die vorhandenen ESP-NOW-Callbacks; je nach Sketch TFT_eSPI, Adafruit GFX/SSD1306, LoRa oder TelnetStream.
3. Vorhandene `device_config.example.h` bzw. `credentials.example.h` neben dem Sketch auf den Namen ohne `.example` kopieren und ausschließlich lokal ausfüllen.
4. Bei OTA eine separate Passwortphrase mit mindestens zwölf Zeichen setzen. Ohne vollständige lokale Konfiguration bleibt OTA deaktiviert; Telnet-Diagnose ist standardmäßig aus. Eine Null-MAC sendet nicht; leere LoRa-Aktionswörter lösen nichts aus.
5. Board-Pinbelegung und Funkfrequenz vor dem Aufspielen prüfen. Diese GitHub-Aufräumaktion programmiert kein angeschlossenes Gerät.

## Entwicklungszweige

- `main` – Standardzweig
- `Receiver---TTGO-PAXCOUNTER-(LORA)`
- `Sender---TTGO-T-Display-S3`

Die Zweige enthalten unterschiedliche Hardware-/Versuchsstände. Sie werden nicht stillschweigend zusammengelegt oder gelöscht. Die Namen bleiben für bestehende Links erhalten.

## Datenschutz und Änderungen

Persönliche Geräteadressen, alte Zugangsdaten und Fotohintergründe gehören nicht ins Repository. Der TFT-Sender verwendet neutrale Statusanzeigen. Lokale Konfiguration wird durch `.gitignore` ausgeschlossen. Vor einem Commit `python tools/check_privacy.py` ausführen. Die Prüfung deckt häufige Muster ab und ersetzt keine vollständige Sicherheitsprüfung.

Neue Commits trennen Konfigurationsschutz (`fix`), Ordnerstruktur (`refactor`) und Dokumentation (`docs`). Historische Bereinigung ändert Commit-IDs; vorhandene Arbeitskopien erst nach Abstimmung neu klonen oder gezielt umstellen. Private Sicherungen gehören niemals auf GitHub.
