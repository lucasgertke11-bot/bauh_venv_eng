#!/bin/bash
# Script para executar o bauh com Python 3.10 do venv

~/.local/share/bauh/venv/bin/python -c "import sys; sys.path.insert(0, '/usr/local/share/bauh'); from bauh.app import main; main()" "$@"