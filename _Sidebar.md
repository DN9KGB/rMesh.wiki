<details>
<summary><a href="Home"><b>Home</b></a></summary>

- [Was ist rMesh?](Home#was-ist-rmesh)
  - [Empfangsbestätigung (ACK)](Home#empfangsbestätigung-ack)
  - [Was ist ein Announce?](Home#was-ist-ein-announce)
  - [Was ist die Peer-Liste](Home#was-ist-die-peer-liste)
  - [Optimierung der Aussendungen](Home#optimierung-der-aussendungen)
- [Wer ist die Zielgruppe von rMesh?](Home#wer-ist-die-zielgruppe-von-rmesh)

</details>
<details>
<summary><a href="1.-Installation"><b>1. Installation</b></a></summary>

- [1.2.1 Download der Binaries](1.-Installation#121-download-der-binaries)
- [1.2.2 Inhalt der Archive](1.-Installation#122-inhalt-der-archive)
- [1.2.3 Flashen der Binaries](1.-Installation#123-flashen-der-binaries)
  - [1.2.3.1 ESP32](1.-Installation#1231-esp32)
  - [1.2.3.2 Lilygo T-Beam](1.-Installation#1232-lilygo-t-beam)
  - [1.2.3.3 Lilygo T3 LoRa32 v1.6.1](1.-Installation#1233-lilygo-t3-lora32-v161)
  - [1.2.3.4 Lilygo T-Lora Pager](1.-Installation#1234-lilygo-t-lora-pager)
  - [1.2.3.5 Heltec V3](1.-Installation#1235-heltec-v3)
  - [1.2.3.6 Heltec V4](1.-Installation#1236-heltec-v4)
  - [1.2.3.7 Heltec Wireless Stick Lite V3](1.-Installation#1237-heltec-wireless-stick-lite-v3)
  - [1.2.3.8 Seeed Sense Cap](1.-Installation#1238-seeed-sense-cap)
- [1.3 Übersicht binary-Offsets](1.-Installation#13-übersicht-binary-offsets)

</details>
<details>
<summary><a href="2.-Konfiguration"><b>2. Konfiguration</b></a></summary>

- [2.1.1 Erstkonfiguration über WLAN](2.-Konfiguration#211-erstkonfiguration-über-wlan)
- [2.1.2 Erstkonfiguration über die serielle Konsole](2.-Konfiguration#212-erstkonfiguration-über-die-serielle-konsole)
- [2.2.1 LoRa](2.-Konfiguration#221-lora)
- [2.2.2 Setup](2.-Konfiguration#222-setup)
- [2.2.3 Network](2.-Konfiguration#223-network)

</details>
<details>
<summary><a href="3.-Bedienung"><b>3. Bedienung</b></a></summary>

- [3.2.1 Gruppen-Tabs einrichten (Desktop-WebUI)](3.-Bedienung#321-gruppen-tabs-einrichten-desktop-webui)
- [3.2.2 Sammelgruppe (Desktop-WebUI)](3.-Bedienung#322-sammelgruppe-desktop-webui)
- [3.2.3 Gruppen und Sammelgruppe (Mobile-WebUI)](3.-Bedienung#323-gruppen-und-sammelgruppe-mobile-webui)
- [3.2.4 Gruppen und Sammelgruppe (Display-Geräte)](3.-Bedienung#324-gruppen-und-sammelgruppe-display-geräte)

</details>
- [4. FAQ ‐ Fragen & Antworten](4.-FAQ-‐-Fragen-&-Antworten)
<details>
<summary><a href="5.-Protokoll"><b>5. Protokoll</b></a></summary>

- [Grundstruktur eines Frames](5.-Protokoll#grundstruktur-eines-frames)
  - [Byte 0: Frame-Typ & Hop-Count](5.-Protokoll#byte-0-frame-typ--hop-count)
  - [Frame-Typen](5.-Protokoll#frame-typen)
- [Header-Payload-Struktur (TLV)](5.-Protokoll#header-payload-struktur-tlv)
  - [Header-Typen](5.-Protokoll#header-typen)
- [MESSAGE_HEADER – Sonderfall](5.-Protokoll#messageheader--sonderfall)
  - [Nachrichten-Typen](5.-Protokoll#nachrichten-typen)
- [Beispiel: Aufbau eines Nachrichten-Frames](5.-Protokoll#beispiel-aufbau-eines-nachrichten-frames)
- [Direktnachricht vs. Gruppennachricht](5.-Protokoll#direktnachricht-vs-gruppennachricht)
  - [Empfang](5.-Protokoll#empfang)
  - [Weiterleitung (Repeat/Flooding)](5.-Protokoll#weiterleitung-repeatflooding)
- [Announce & Peer-Aufbau](5.-Protokoll#announce--peer-aufbau)
- [Routing-Tabelle](5.-Protokoll#routing-tabelle)
- [Frequenz & SyncWord](5.-Protokoll#frequenz--syncword)

</details>
<details>
<summary><a href="6.-Ideen-&-Konzepte"><b>6. Ideen & Konzepte</b></a></summary>

- [Übersicht](6.-Ideen-&-Konzepte#übersicht)

</details>
<details>
<summary>&nbsp;&nbsp;&nbsp;&nbsp;<a href="6.1.-Payload-Komprimierung"><b>6.1. Payload Komprimierung</b></a></summary>

&nbsp;&nbsp;&nbsp;&nbsp;- [Ziel](6.1.-Payload-Komprimierung#ziel)
&nbsp;&nbsp;&nbsp;&nbsp;- [Ist-Zustand (relevant)](6.1.-Payload-Komprimierung#ist-zustand-relevant)
&nbsp;&nbsp;&nbsp;&nbsp;- [Abwärtskompatibilität (harte Anforderung)](6.1.-Payload-Komprimierung#abwärtskompatibilität-harte-anforderung)
&nbsp;&nbsp;&nbsp;&nbsp;  - [Empfohlener Signalisierungsweg](6.1.-Payload-Komprimierung#empfohlener-signalisierungsweg)
&nbsp;&nbsp;&nbsp;&nbsp;  - [Was bleibt zwingend unkomprimiert (Minimalliste)](6.1.-Payload-Komprimierung#was-bleibt-zwingend-unkomprimiert-minimalliste)
&nbsp;&nbsp;&nbsp;&nbsp;  - [Konsequenz für das Frame-Layout](6.1.-Payload-Komprimierung#konsequenz-für-das-frame-layout)
&nbsp;&nbsp;&nbsp;&nbsp;  - [Abwärtskompatibilitäts-Folge (wichtig!)](6.1.-Payload-Komprimierung#abwärtskompatibilitäts-folge-wichtig)
&nbsp;&nbsp;&nbsp;&nbsp;  - [Realistisches Einsparpotential](6.1.-Payload-Komprimierung#realistisches-einsparpotential)
&nbsp;&nbsp;&nbsp;&nbsp;- [Algorithmus-Wahl](6.1.-Payload-Komprimierung#algorithmus-wahl)
&nbsp;&nbsp;&nbsp;&nbsp;- [Robustheit gegen LoRa-Bitfehler](6.1.-Payload-Komprimierung#robustheit-gegen-lora-bitfehler)
&nbsp;&nbsp;&nbsp;&nbsp;- [Last auf den Nodes](6.1.-Payload-Komprimierung#last-auf-den-nodes)
&nbsp;&nbsp;&nbsp;&nbsp;- [Wo einhängen](6.1.-Payload-Komprimierung#wo-einhängen)
&nbsp;&nbsp;&nbsp;&nbsp;- [Offene Fragen / TODO vor Implementierung](6.1.-Payload-Komprimierung#offene-fragen--todo-vor-implementierung)
&nbsp;&nbsp;&nbsp;&nbsp;- [Per-Peer-Capability-Tracking](6.1.-Payload-Komprimierung#per-peer-capability-tracking)
&nbsp;&nbsp;&nbsp;&nbsp;  - [Wie die Capability erkannt wird](6.1.-Payload-Komprimierung#wie-die-capability-erkannt-wird)
&nbsp;&nbsp;&nbsp;&nbsp;  - [Default bei unbekannter Capability](6.1.-Payload-Komprimierung#default-bei-unbekannter-capability)
&nbsp;&nbsp;&nbsp;&nbsp;  - [Komplikation: Relay durch uns für Frames Anderer](6.1.-Payload-Komprimierung#komplikation-relay-durch-uns-für-frames-anderer)
&nbsp;&nbsp;&nbsp;&nbsp;  - [Speicher-Aufwand in der Peer-Struktur](6.1.-Payload-Komprimierung#speicher-aufwand-in-der-peer-struktur)
&nbsp;&nbsp;&nbsp;&nbsp;  - [Verfall der Capability-Info](6.1.-Payload-Komprimierung#verfall-der-capability-info)
&nbsp;&nbsp;&nbsp;&nbsp;- [Empfohlener nächster Schritt](6.1.-Payload-Komprimierung#empfohlener-nächster-schritt)

</details>
<details>
<summary>&nbsp;&nbsp;&nbsp;&nbsp;<a href="6.2.-Routing-Metric-System"><b>6.2. Routing Metric System</b></a></summary>

&nbsp;&nbsp;&nbsp;&nbsp;- [Ziel](6.2.-Routing-Metric-System#ziel)
&nbsp;&nbsp;&nbsp;&nbsp;- [Warum Babel statt BGP](6.2.-Routing-Metric-System#warum-babel-statt-bgp)
&nbsp;&nbsp;&nbsp;&nbsp;- [Designübersicht](6.2.-Routing-Metric-System#designübersicht)
&nbsp;&nbsp;&nbsp;&nbsp;- [1. Linkkosten (Per-Hop Cost)](6.2.-Routing-Metric-System#1-linkkosten-per-hop-cost)
&nbsp;&nbsp;&nbsp;&nbsp;  - [Vorschlag: SNR-basierte Cost-Funktion](6.2.-Routing-Metric-System#vorschlag-snr-basierte-cost-funktion)
&nbsp;&nbsp;&nbsp;&nbsp;  - [Optional: ETX-artiger Bonus aus Loss-Rate](6.2.-Routing-Metric-System#optional-etx-artiger-bonus-aus-loss-rate)
&nbsp;&nbsp;&nbsp;&nbsp;  - [UDP/WiFi-Peers](6.2.-Routing-Metric-System#udpwifi-peers)
&nbsp;&nbsp;&nbsp;&nbsp;- [2. Pfadmetrik & Datenstrukturen](6.2.-Routing-Metric-System#2-pfadmetrik--datenstrukturen)
&nbsp;&nbsp;&nbsp;&nbsp;  - [`Route` erweitern](6.2.-Routing-Metric-System#route-erweitern)
&nbsp;&nbsp;&nbsp;&nbsp;  - [Persistenz](6.2.-Routing-Metric-System#persistenz)
&nbsp;&nbsp;&nbsp;&nbsp;- [3. Beacon-Payload (Erweiterung der bestehenden v1-Idee)](6.2.-Routing-Metric-System#3-beacon-payload-erweiterung-der-bestehenden-v1-idee)
&nbsp;&nbsp;&nbsp;&nbsp;- [4. Selektion & Update-Logik](6.2.-Routing-Metric-System#4-selektion--update-logik)
&nbsp;&nbsp;&nbsp;&nbsp;  - [Empfang eines v2-Eintrags `(dst, advertised_metric, seqno, hop)` von Nachbar `N`](6.2.-Routing-Metric-System#empfang-eines-v2-eintrags-dst-advertisedmetric-seqno-hop-von-nachbar-n)
&nbsp;&nbsp;&nbsp;&nbsp;  - [Feasibility (Babel-Light)](6.2.-Routing-Metric-System#feasibility-babel-light)
&nbsp;&nbsp;&nbsp;&nbsp;  - [Eigene Seqno](6.2.-Routing-Metric-System#eigene-seqno)
&nbsp;&nbsp;&nbsp;&nbsp;  - [Hysterese gegen Flapping](6.2.-Routing-Metric-System#hysterese-gegen-flapping)
&nbsp;&nbsp;&nbsp;&nbsp;  - [Aging](6.2.-Routing-Metric-System#aging)
&nbsp;&nbsp;&nbsp;&nbsp;- [5. Beacon-Schedule](6.2.-Routing-Metric-System#5-beacon-schedule)
&nbsp;&nbsp;&nbsp;&nbsp;- [6. Migration & Kompatibilität](6.2.-Routing-Metric-System#6-migration--kompatibilität)
&nbsp;&nbsp;&nbsp;&nbsp;- [7. UI / Debug](6.2.-Routing-Metric-System#7-ui--debug)
&nbsp;&nbsp;&nbsp;&nbsp;- [8. Offene Punkte](6.2.-Routing-Metric-System#8-offene-punkte)
&nbsp;&nbsp;&nbsp;&nbsp;- [9. Realisierung in Phasen](6.2.-Routing-Metric-System#9-realisierung-in-phasen)
&nbsp;&nbsp;&nbsp;&nbsp;  - [Phase 1 — Linkkosten + erweiterter Beacon (klein, isoliert)](6.2.-Routing-Metric-System#phase-1--linkkosten--erweiterter-beacon-klein-isoliert)
&nbsp;&nbsp;&nbsp;&nbsp;  - [Phase 2 — Feasibility & Hysterese](6.2.-Routing-Metric-System#phase-2--feasibility--hysterese)
&nbsp;&nbsp;&nbsp;&nbsp;  - [Phase 3 — Trigger-Updates & UI](6.2.-Routing-Metric-System#phase-3--trigger-updates--ui)
&nbsp;&nbsp;&nbsp;&nbsp;  - [Phase 4 (optional) — ETX / Loss-Rate](6.2.-Routing-Metric-System#phase-4-optional--etx--loss-rate)
&nbsp;&nbsp;&nbsp;&nbsp;- [10. Verifikation](6.2.-Routing-Metric-System#10-verifikation)
&nbsp;&nbsp;&nbsp;&nbsp;- [Referenzen](6.2.-Routing-Metric-System#referenzen)
&nbsp;&nbsp;&nbsp;&nbsp;- [Verhältnis zur ROUTING_INFO-Payload-Idee](6.2.-Routing-Metric-System#verhältnis-zur-routinginfo-payload-idee)

</details>
