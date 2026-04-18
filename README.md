# Python packaging exercise

This repository contains a classroom exercises focused on python packaging in a Debian/Linux enviroment.

The main purpose of the exercise was to understand how `pyproject.toml` is used to package Python code, how a `src/` layout is organized, and how python modules can be exposed as command-line tools.

The exercise was part of learning Bash/Linux workflow on Raspberry Pi Zero 2W, with the main technical focus placed on python packaging.

## Learning goals

- Understand the role of `pyproject.toml`
- Learn how to organize python code using a `src/` layout
- Practice working with packaged command-line tools.
- Strengthen Linux/Bash workflow in a Debian enviroment

## Enviroment

- Raspberry Pi Zero 2W
- debian GNU/Linux
- Bash
- Python 3
- Git
- Typer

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
