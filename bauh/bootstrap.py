import os, sys, subprocess, json

BASE = os.path.expanduser("~/.local/share/bauh")
VENV = f"{BASE}/venv"
CONFIG = os.path.expanduser("~/.config/bauh/env.json")
SOURCE = "/usr/local/share/bauh"
BAUH_PACKAGE = os.path.join(SOURCE, "bauh")

def ensure_dirs():
    os.makedirs(BASE, exist_ok=True)
    os.makedirs(os.path.dirname(CONFIG), exist_ok=True)

def venv_exists():
    return os.path.exists(f"{VENV}/bin/python")

def create_venv():
    pyenv_root = os.path.expanduser('~/.pyenv')
    pyenv_bin = os.path.join(pyenv_root, 'bin')
    env = {'PYENV_ROOT': pyenv_root, 'PATH': pyenv_bin + ':' + os.environ.get('PATH', '')}
    subprocess.run(["pyenv", "install", "-s", "3.10.13"], env=env, check=True)
    subprocess.run(["pyenv", "virtualenv", "-f", "3.10.13", "bauh-env"], env=env, check=True)
    subprocess.run(["cp", "-r",
                    os.path.expanduser("~/.pyenv/versions/bauh-env"),
                    VENV], check=True)
    venv_pip = f"{VENV}/bin/pip"
    subprocess.run([venv_pip, "install", "--upgrade", "pip"], check=True)
    subprocess.run([venv_pip, "install", "pyqt5", "requests", "colorama", "pyyaml", "python-dateutil"], check=True)
    json.dump({"venv": VENV}, open(CONFIG, "w"))

def run():
    python = f"{VENV}/bin/python"
    bauh_main = os.path.join(BAUH_PACKAGE, "app.py")
    os.execv(python, [python, bauh_main])

def main():
    ensure_dirs()

    if not venv_exists():
        create_venv()

    run()

if __name__ == "__main__":
    main()
