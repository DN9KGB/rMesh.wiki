**Wiki ist im Aufbau**

# Willkommen im rMesh Wiki!

## Was ist rMesh?

rMesh ist ein schlankes Messenger-Protokoll für LoRa-Netzwerke mit einem klaren Ziel: Textnachrichten sicher und zuverlässig über Funk zustellen – so effizient wie möglich. Durch die Konzentration auf die Kommunikation den Verzicht auf unnötige Aussendungen, soll eine Überlastung der Nutzfrequenz, wie sie bei vielen anderen Mesh-Anwendungen zu beobachten ist, verhindert werden.

Jede übermittelte Nachricht wird vom Empfänger bestätigt (ACK). Eine Station wiederholt solange die Nachricht, bis sie bestätigt wurde. Bei Überschreitung der erlaubten Versuche, wird die Gegenstation aus den Peers gelöscht und keine Nachricht mehr gesendet, bis ein erneuter **Announce ACK** stattgefunden hat, sich die Stationen also erfolgreich gefunden haben.

### Was ist ein Announce?


