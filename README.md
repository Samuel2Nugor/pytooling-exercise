# Python packaging exercise

This repository contains exercises focused on python packaging in a Debian/Linux enviroment.

The main purpose of the exercise was to understand how `pyproject.toml` is used to package Python code, how a `src/` layout is organized, and how python modules can be exposed as command-line tools.

The exercise was part of learning Bash/Linux workflow on Raspberry Pi Zero 2W, with the main technical focus placed on python packaging.

## Learning goals

- Understand the role of `pyproject.toml`
- Learn how to organize python code using a `src/` layout
- Practice working with packaged command-line tools.
- Strengthen Linux/Bash workflow in a Debian enviroment


## What needs to be installed(Prepare once)

Only install this if they are not already available in your Debian GNU/Linux enviroment.

```bash
 sudo apt update
 sudo apt install curl
 sudo apt install iputils-ping
 sudo apt install net-tools
 mkdir -p $HOME/.local/bin
 echo 'export PATH="$HOME/.local/bin:$PATH"' >> ~/.bashrc
 source ~/.bashrc
 curl -LsSf https://astral.sh/uv/install.sh | sh

## Enviroment

- Raspberry Pi Zero 2W
- debian GNU/Linux
- Bash


## Run the code

There are three modes but we only used one in class.

1. pip install . --break-system-packages      //used in class
2. pip install -e .                          //the code needs to be runned in a virtual enviroment
3. uv (recommended)                         // after cloning run:
```bash
uv sync
uv run net --help
  

### Examples with pip install

- iot --help
- iot greet <name>
- net --help
- net scan 192.168.1.0/24
- net mac <ip>

### Examples with uv

- uv run net --help
- uv run net ispi <mac>

## Repository structure

```text
py-tooling/
|-- pyrpoject.toml
|-- README.md
|--src/
    |--iot/
    |   |-- __init__.py
    |   |-- __main__.py
    |   `-- main.py
    `-- net/
        |-- __init__.py
        |-- __main__.py
        `-- main.py



