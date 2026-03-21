**Wiki ist im Aufbau**

# Willkommen im rMesh Wiki!

## Was ist rMesh?

rMesh ist ein schlankes Messenger-Protokoll für LoRa-Netzwerke mit einem klaren Ziel: Textnachrichten sicher und zuverlässig über Funk zustellen – so effizient wie möglich. Durch die Konzentration auf die Kommunikation den Verzicht auf unnötige Aussendungen, soll eine Überlastung der Nutzfrequenz, wie sie bei vielen anderen Mesh-Anwendungen zu beobachten ist, verhindert werden.

Das Projekt **rMesh** wurde von Jochen Färber DH1NFJ gestartet und maßgeblich entwickelt. Leider wurde die Weiterentwicklung nach kurzer Zeit eingestellt, weshalb wir das Projekt nun unter eigener Regie weiterführen möchten. Wir fanden rMesh einfach zu gut, um es nicht weiter zu betreiben. Viele andere OMs waren ebenfalls unserer Meinung. rMesh hat einfach etwas ganz Besonderes!

rMesh bietet ausschließlich Weboberflächen für die Nutzung durch Anwender. Es ist daher ein Gerät mit Webbrowser (PC, Mobiltelefon, Tablet etc.) erforderlich. Eine Smartphone-App für rMesh existiert nicht, ebensowenig wird die BLE Schnittstelle der Boards unterstützt.

Falls kein WLAN Netzwerk zur Verfügung steht, mit dem sich der Node verbinden kann, öffnet der Node selbständig einen WLAN Accesspoint, mit dem man sich verbinden kann um auf die Weboberflächen zuzugreifen.

### Empfangsbestätigung (ACK)

Jede übermittelte Nachricht wird vom Empfänger bestätigt (ACK). Eine Station wiederholt solange die Nachricht, bis sie bestätigt wurde. Bei Überschreitung der erlaubten Versuche, wird die Gegenstation aus den Peers gelöscht und keine Nachricht mehr gesendet, bis ein erneuter **Announce ACK** stattgefunden hat, sich die Stationen also erfolgreich gefunden haben.

### Was ist ein Announce?

Mit einem Announce machen sich Stationen bekannt. Station A sendet einen **Announce**. Dies wird von Station B gehört. Station B sendet einen **Announce ACK** zurück. Damit wissen beide Stationen, dass sie miteinander kommuniziueren können. Nachrichten werden fortan zwischen beiden Stationen ausgetauscht. Beide Stationen setzen das Rufzeichen der Gegenstation in die Peer-Liste. Auf einen **Announce** können sich auch mehrere andere Stationen zurückmelden. Ein Announce wird periodisch automatisch gesendet, kann aber übe rdie WebUI auch manuell ausgelöst werden. Announces werden nicht repeatet. 

### Was ist die Peer-Liste

Hier stehen alle Stationen drin, welche ein Node direkt hört. Wurde mit einer der Stationen ein **Announce ACK** volzogen, erscheint diese Station in grüner Schrift. Ist eine Station in Roter Schrift zu sehen, wurde diese zwar gehört, aber es ist aktuell kein Nachrichtenaustausch möglich (z.B. zu schwaches Signal). Mit jeder Station die hier in grüner Schrift aufgeführt ist, werden Nachrichten ausgetauscht.

### Optimierung der Aussendungen

Wenn Station A eine Nachricht an Station B aussendet, und diese von mehreren Stationen gehört wird (Station B, C und D), kann diese nicht nur von der Ziel-Station B bestätigt werden, sondern auch von den anderen Stationen C und D. Damit erspart sich Station A das Aussenden der gleichen Nachricht an Station C und D, da sie bereits die ACKs von ihnen erhalten hat. Damit nicht alle Stationen ihre ACKs gleichzeitig senden, läuft ein interner Timer im Node ab, welcher die Aussendung des ACKs in einer gewissen Zeitspanne zufällig macht. Damit sollen Kollisionen unter den Empfänger-Nodes und damit auch die Anzahl der Aussendungen minimiert werden.

## Wer ist die Zielgruppe von rMesh?

rMesh hat einen besonderen Anspruch an die Effizienz bei der Übertragung von Nachrichten in einem funkbasierten Mesh-Netzwerk. Es soll keine Konkurrenz zu anderen Mesh-Systemen wie MeshTastic, MeshCore oder MeshCom darstellen, sondern eine nützliche Ergänzung. Zu Beginn war es nur für den Einsatz im Amateurfunk konzipiert. Seit Version 1.0.27 kann man einen Preset für den unlizenzierten 868 MHz ISM Bereich einstellen. Es gibt technische Vorkehrungen, damit sich der lizenzierte und unlizenzierte Betrieb von rMesh nicht vermischen können und unabhängig voneinander funktionieren.

Ideal ist die Nutzung von rMesh in kleineren Nutzerkreisen bis zu 40 Personen. So ist rMesh zum Beispiel Ideal als **OV-Telefon** oder für Notfunkzwecke einsetzbar. Für die überregionale Nutzung über große Distanzen und mit sehr vielen Teilnehmern ist rMesh nicht vorgesehen.

Die für viele OM's bekannte Nutzeroberfläche, die nicht nur zufällig an alte Packet Radio Zeiten (Graphic Packet) erinnert, macht die Bedienung am PC sehr einfach und effizient. Aber auch für Benutzer von Mobilen Geräten (Mobiltelefon, Tablet) gibt es eine angepasste Oberfläche, über diese rMesh gut zu Bedienen ist.

<img width="714" height="462" alt="grafik" src="https://github.com/user-attachments/assets/45d5055d-0067-4989-a8f0-f9f874041b91" />

<img width="275" height="533" alt="grafik" src="https://github.com/user-attachments/assets/018ae1ef-cf35-4265-a98d-3c45db29cdeb" />

