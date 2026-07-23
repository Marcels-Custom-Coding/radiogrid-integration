# Radio Grid – gemeinsamer Sender-Speicher

Optionale **Home-Assistant-Integration** zur
[Radio Grid Card for Music Assistant](https://github.com/Marcels-Custom-Coding/radio-grid-card).

Standardmäßig legt die Karte ihren Sender-Pool im **Frontend-User-Storage** ab –
das ist **pro HA-Benutzer** getrennt. Diese Integration verschiebt den Speicher
**serverseitig**, sodass **alle Benutzer denselben Sender-Pool** sehen.

- Speicher liegt unter `<config>/.storage/radiogrid.pool` – überlebt Neustarts.
- Kein zusätzlicher Speicherort, kein YAML, kein externer Dienst.
- Die Karte erkennt die Integration **automatisch**. Ist sie installiert →
  gemeinsamer Pool. Ist sie es nicht → bisheriger Per-User-Fallback.

## Installation

### HACS

1. HACS → **Integrationen** → ⋮ → **Benutzerdefinierte Repositories** →
   URL `https://github.com/Marcels-Custom-Coding/radiogrid-integration`
   eintragen, Kategorie **Integration**
2. „Radio Grid (shared storage)" herunterladen
3. Home Assistant **neu starten**
4. Einstellungen → **Geräte & Dienste** → **Integration hinzufügen** →
   „Radio Grid" → bestätigen

### Manuell

1. Ordner `custom_components/radiogrid/` nach `<config>/custom_components/` kopieren
2. Home Assistant neu starten und die Integration wie oben hinzufügen

## Wie es funktioniert

Die Integration registriert zwei WebSocket-Befehle, die die Karte nutzt:

| Befehl | Wirkung |
|---|---|
| `radiogrid/get` | Liefert den gemeinsamen Pool (jeder angemeldete Benutzer) |
| `radiogrid/set` | Speichert den Pool (jeder angemeldete Benutzer) |

Nach der Installation **einmal** die Verwaltungs-Karte öffnen und speichern –
ab dann liegt der Pool zentral. Ein bereits per-Benutzer angelegter Pool wird
nicht automatisch migriert; einfach einmal in der Verwaltung neu speichern.

## Lizenz

MIT – siehe [LICENSE](LICENSE).
