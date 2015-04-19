# How to build Impac't on Linux

Thanks to a port by @schwebke Impac't is supporting Linux since [version 1.0.5-patch1](https://github.com/ola-ct/impac-t/releases/tag/v1.0.5-patch1).

## Installing modules

```
sudo apt-get install libsfml-dev libbox2d-dev libglew-dev libboost1.54-all-dev git
```

## Clone repository

```
git clone https://github.com/ola-ct/impac-t.git
```

## Build

```
cd impac-t/Impact
make
```

A C++11 compiler is needed to build the Impac't binary, e.g. GCC 4.7.x or newer.

## Missing features

 * "Load level" is currently disabled. [This feature needs a volunteer to implement it](https://github.com/ola-ct/impac-t/issues/22).
