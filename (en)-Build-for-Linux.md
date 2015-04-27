# How to build Impac't on Linux

Thanks to a port by @schwebke Impac't is supporting Linux since [version 1.0.5-patch1](https://github.com/ola-ct/impac-t/releases/tag/v1.0.5-patch1).

![Level 10 running on Xubuntu 14.10 Desktop in VMWare Player 5.0.2 hosted on 64 bit Windows 7](level10-linux.png)

_Level 10 running on Xubuntu 14.10 Desktop in VMWare Player 5.0.2 hosted on Windows 7 (64 bit)._

A C++11 compiler is needed to build the Impac't binary, e.g. GCC 4.7.x or newer:

```
sudo apt-get install g++
```


Install libraries needed by Impac't:

```
sudo apt-get install zlib1g-dev libsfml-dev libbox2d-dev libglew-dev libgtk-3-dev
sudo apt-get install libboost-signals-dev libboost-regex-dev libboost-serialization-dev
```

Install the Git client and (optionally) the Git GUI:

```
sudo apt-get install git
sudo apt-get install git-gui
```



Clone the Impac't repository:

```
git clone https://github.com/ola-ct/impac-t.git
```

Go to newly created directory and build the binary:

```
cd impac-t/Impact
make
```

## Missing features

 * "Load level" is currently disabled. [Volunteers wanted!](https://github.com/ola-ct/impac-t/issues/22)
