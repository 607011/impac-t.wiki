# Wie man Impac't unter Linux zum Laufen bekommen

Dank [Kai Schwebkes](http://www.schwebke.com/) Portierung läuft Impac't seit [Version 1.0.5-patch1](https://github.com/ola-ct/impac-t/releases/tag/v1.0.5-patch1) auch unter Linux.

![Level 10 unter Xubuntu 14.10 Desktop im VMWare Player 5.0.2, gehostet auf einem 64-bittigen Windows 7](level10-linux.png)

_Level 10 unter Xubuntu 14.10 Desktop im VMWare Player 5.0.2, gehostet auf einem 64-bittigen Windows 7._

Um die Quellen zu übersetzen, benötigen Sie einen C++11-Compiler, zum Beispiel GCC 4.7.x oder neuer, wie er in aktuellen Linux-Distributionen zu finden ist:

```
sudo apt-get install g++
```

Impac't bedient sich einiger Bibliotheken, die gegebenenfalls nachzuinstallieren sind:

```
sudo apt-get install zlib1g-dev libsfml-dev libbox2d-dev libglew-dev
sudo apt-get install libboost-signals-dev libboost-regex-dev libboost-serialization-dev
```

Zum Klonen des Repositorys ist der Git-Client erforderlich. Das GUI hat sich ebenfalls als sehr nützlich erwiesen:

```
sudo apt-get install git
sudo apt-get install git-gui
```

Nun können Sie eine Kopie des Repository herunterladen:

```
git clone https://github.com/ola-ct/impac-t.git
```

Wechseln Sie in das neu angelegte Verzeichnis und führen Sie den Build aus:

```
cd impac-t/Impact
make
```

## Fehlende Features

 * Die Option "Load level" ist deaktiviert. [Freiwillige gesucht!](https://github.com/ola-ct/impac-t/issues/22)
