# Wie man Impac't unter Linux zum Laufen bekommt

Dank [Kai Schwebkes](http://www.schwebke.com/) Portierung läuft Impac't seit [Version 1.0.5-patch1](https://github.com/ola-ct/impac-t/releases/tag/v1.0.5-patch1) auch unter Linux.

![Level 10 unter Xubuntu 14.10 Desktop im VMWare Player 5.0.2, gehostet auf einem 64-bittigen Windows 7](level10-linux.png)

_Level 10 unter Xubuntu 14.10 Desktop im VMWare Player 5.0.2, gehostet auf einem 64-bittigen Windows 7._

Um die Quellen zu übersetzen, benötigen Sie einen C++11-Compiler, zum Beispiel GCC 4.7.x oder neuer, wie er in aktuellen Linux-Distributionen zu finden ist:

```
sudo apt-get -y install g++
```

Impac't bedient sich einiger Bibliotheken, die gegebenenfalls nachzuinstallieren sind:

```
sudo apt-get -y install zlib1g-dev libsfml-dev libbox2d-dev libglew-dev libgtk-3-dev
sudo apt-get -y install libboost-signals-dev libboost-regex-dev libboost-serialization-dev
sudo apt-get -y install libboost-system-dev libboost-filesystem-dev
```

Zum Klonen des Repositorys ist der Git-Client erforderlich. Das GUI hat sich ebenfalls als sehr nützlich erwiesen:

```
sudo apt-get -y install git
sudo apt-get -y install git-gui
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

Impac't speichert seine Einstellungen im Ordner .impact des Benutzerverzeichnisses. Dieses Verzeichnisse und weitere Unterverzeichnisse legen folgende Befehle an:

```
mkdir ~/.impact
ln -s $(readlink -f resources/*/) ~/.impact/
```
