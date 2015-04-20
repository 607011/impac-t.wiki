# Levels bauen

## Soundeffekte

Die Soundeffekte stecken in OGG-kodierten Audiodateien im Projektverzeichnis Impact/resources/soundfx. Sie können sie gegen eigene austauschen. Die folgende Tabelle listet auf, welche Datei welchen Sound enthält.

| Dateiname             | wird abgespielt, wenn …                                              |
| --------------------- | -------------------------------------------------------------------- |
| startup.ogg           | der Willkommensbildschirm erscheint                                  |
| ball-out.ogg          | der Ball aus dem Bildschirm fliegt                                   |
| block-hit.ogg         | ein Block vom Ball getroffen wird                                    |
| explosion.ogg         | ein Block explodiert                                                 |
| killing-spree.ogg     | eine bestimmte Anzahl Blöcke in einer bestimmten Zeit zerstört wurde |
| level-complete.ogg    | alle Blöcke des Levels abgeräumt wurden                              |
| new-ball.ogg          | ein neuer Ball auf dem Bildschirm erscheint                          |
| new-life.ogg          | der Spieler einen Extraball spendiert bekommt                        |
| racket-hit.ogg        | der Ball auf den Schläger trifft                                     |
| penalty.ogg           | der Schläger einen Block berührt, der nicht fällt                    |
| racket-hit-block.ogg  | der Schläger einen fallenden Block einsammelt                        |
| highscore.ogg         | der Highscore übertroffen wurde                                      |
| bumper.ogg            | der Ball einen Bumper trifft                                         |

## Tile-Eigenschaften im Level-Editor

Das physikalische Verhalten der Spielobjekte (Blöcke, Ball, Schläger, Wände, Bumper) lässt sich durch Verändern diverser Eigenschaften (Properties) im [Tiled Map Editor](http://www.mapeditor.org/) beeinflussen.

### Eigenschaften der Karte

| Name | Typ | Vorgabe | Anmerkung |
| ---- | --- | ------- | --------- |
| `Gravity` | Gleitkommazahl (0…∞) | 9,81 | Schwerkraft des Levels in Pixel/s² |
| `WallRestitution` | Gleitkommazahl (0…1) | 1 | Stoßzahl der Wände |
| `ExplosionParticlesCollideWithBall` | "true" oder "false" | "false" | wenn "true", dann beeinflussen die Explosionspartikel die Kinetik des Balls |
| `KillingSpreeBonus` | positive Ganzzahl | 1000 | Extrapunkte für besonders schnelles Zerstören von Blöcken |
| `KillingSpreeInterval` | positive Ganzzahl | 2500 | Zeitintervall in Millisekunden, innerhalb dessen `KillingsPerKillingSpree` Blöcke abgeschossen werden müssen, um `KillingSpreeBonus` Punkte extra zu erhalten |
| `KillingsPerKillingSpree` | positive Ganzzahl | 5 | wie viel Blöcke müssen innerhalb von `KillingSpreeInterval` Millisekunden für einen Bonus abgeschossen werden |
| `Author` | String | "" | Name des Level-Autors (optional) |
| `Credits` | String | "" | Danksagungen vom Level-Autor, beispielsweise für die verwendeten Grafiken (optional) |
| `Name` | String | "" | Name des Levels (optional) |


### Eigenschaften der Kacheln

| Name | Typ | Vorgabe | Anmerkung |
| ---- | --- | ------- | --------- |
| Name | Zeichenfolge | "" | "Racket" für Schläger, "Ball" für Ball, "Wall" für Wand, "Bumper" für Bumper; alle anderen Objekte sind die abzuschießenden Blöcke |
| `Points` | positive Ganzzahl | 0 | Punkte, die das Abschießen einbringt (nur für Blöcke) |
| `Fixed` | "true" oder "false" | "false" | wenn "true", dann ist das Objekt statisch (es kann sich nicht bewegen), gleichbedeutend zu Name = "Wall" |
| `Restitution` | Gleitkommazahl (0…1) | 0,9 | Stoßzahl; 0 bedeutet ein vollkommen unelastischer Stoß, 1 ein vollkommen elastischer |
| `Density` | Gleitkommazahl (0…∞) | Blöcke: 20; Ball: 2; Schläger: 5 | Dichte; alle Angaben sollten sich ungefähr in derselben Größenordnung befinden; man kann sie sich wie die Dichteangaben in der realen Welt mit der Einheit g/cm³ vorstellen |
| `Friction` | Gleitkommazahl (0…1) | 0,71 | Reibungszahl; 0 = die Oberfläche ist reibungsfrei; 1 = die Oberfläche ist extrem rau. |
| `LinearDamping` | Gleitkommazahl (0…∞) | Block: 5 | Dämpfung der Geschwindigkeit ("Luftreibungszahl") |
| `AngularDamping` | Gleitkommazahl (0…∞) | Block: 5 | Dämpfung der Rotationsgeschwindigkeit |
| `GravityScale` | Gleitkommazahl  (0…∞) | 2 | die für die Map eingestellte Schwerkraft (`Gravity`) wirkt mit diesem Faktor auf den Block, wenn er fällt. |
| `Smooth` | "true" oder "false" | "true" | 1 = Objekt wird mit Kantenglättung dargestellt, 0 = ohne Kantenglättung |
| `MinimumKillImpulse` | positive Ganzzahl | 50 | Mindestimpuls, mit dem ein Block getroffen werden muss, damit er sofort zerstört wird |
| `MinimumHitImpulse` | positive Ganzzahl | 5 | Mindestimpuls, mit dem ein Block getroffen werden muss, damit er fällt |
| `ScaleGravityBy` | Gleitkommazahl  (0…∞) | 1 | Faktor, mit dem die Schwerkraft multipliziert wird, wenn der Block zerstört wird |
| `ScaleGravitySeconds` | Gleitkommazahl  (0…∞) | 0 | `ScaleGravityBy` wirkt so viel Sekunden lang wie angegeben |
| `ScaleBallDensityBy` | Gleitkommazahl  (0…∞) | 1 | Faktor, mit dem die Dichte des Balls multipliziert wird, wenn der Block zerstört wird |
| `ScaleBallDensitySeconds` | Gleitkommazahl  (0…∞) | 0 | `ScaleBallDensityBy` wirkt so viel Sekunden lang wie angegeben |
| `EarthquakeSeconds` | Gleitkommazahl  (0…∞) | 15 | Dauer des Bebens, wenn der Block zerstört wird |
| `EarthquakeIntensity` | Gleitkommazahl  (0…10) | 5 | Stärke des Bebens, wenn der Block zerstört wird |
| `Impulse` | Gleitkommazahl  (0…∞) | 20 | Impuls, der an ein Objekt abgegeben wird, wenn es ein Objekt vom Typ "Bumper" berührt |