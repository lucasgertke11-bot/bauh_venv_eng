#!/usr/bin/env python3

import os
import sys
import shutil
import urllib.request
import subprocess

NAME = 'bauh'

file_dir = os.path.dirname(os.path.abspath(__file__))
os.chdir(file_dir)

def log(msg):
    print(f"[instalador] {msg}")

def check_pyenv():
    pyenv_root = os.path.expanduser('~/.pyenv')
    if os.path.exists(os.path.join(pyenv_root, 'bin', 'pyenv')):
        return True
    return False

def install_pyenv():
    log("Instalando pyenv...")
    pyenv_install_script = os.path.expanduser('~/.pyenv-install.sh')
    urllib.request.urlretrieve('https://pyenv.run', pyenv_install_script)
    subprocess.run(['bash', pyenv_install_script], env={'PYENV_ROOT': os.path.expanduser('~/.pyenv'), 'PATH': os.environ.get('PATH', '')})
    if os.path.exists(pyenv_install_script):
        os.remove(pyenv_install_script)

def ensure_pyenv():
    if not check_pyenv():
        install_pyenv()
    pyenv_root = os.path.expanduser('~/.pyenv')
    pyenv_bin = os.path.join(pyenv_root, 'bin')
    if pyenv_bin not in os.environ.get('PATH', ''):
        os.environ['PATH'] = pyenv_bin + ':' + os.environ.get('PATH', '')
    subprocess.run(['pyenv', 'exec', '--version'], capture_output=True, env={'PYENV_ROOT': pyenv_root, 'PATH': pyenv_bin + ':' + os.environ.get('PATH', '')})
    return pyenv_root

def create_bauh_venv():
    bauh_base = os.path.expanduser('~/.local/share/bauh')
    bauh_venv = os.path.join(bauh_base, 'venv')
    pyenv_root = os.path.expanduser('~/.pyenv')
    pyenv_bin = os.path.join(pyenv_root, 'bin')
    env = {'PYENV_ROOT': pyenv_root, 'PATH': pyenv_bin + ':' + os.environ.get('PATH', '')}
    os.makedirs(bauh_base, exist_ok=True)
    log("Instalando Python 3.10.13 via pyenv...")
    subprocess.run(['pyenv', 'install', '-s', '3.10.13'], env=env, check=True)
    log("Criando virtualenv bauh-env...")
    subprocess.run(['pyenv', 'virtualenv', '-f', '3.10.13', 'bauh-env'], env=env, check=True)
    log("Copiando venv para local fixo...")
    if os.path.exists(bauh_venv):
        shutil.rmtree(bauh_venv)
    shutil.copytree(os.path.join(pyenv_root, 'versions', 'bauh-env'), bauh_venv)
    log("Instalando dependências do bauh no venv...")
    venv_python = os.path.join(bauh_venv, 'bin', 'python')
    venv_pip = os.path.join(bauh_venv, 'bin', 'pip')
    subprocess.run([venv_python, '-m', 'pip', 'install', '--upgrade', 'pip'], check=True)
    req_file = os.path.join(file_dir, 'requirements.txt')
    subprocess.run([venv_python, '-m', 'pip', 'install', '-r', req_file, '--target', os.path.join(bauh_venv, 'lib', 'python3.10', 'site-packages')], check=True)
    return bauh_venv

def venv_exists():
    venv_path = os.path.expanduser('~/.local/share/bauh/venv')
    return os.path.exists(os.path.join(venv_path, 'bin', 'python'))

def main():
    print("")
    print("╔══════════════════════════════════════════════════════╗")
    print("║           BAUH MODIFICADO - INSTALADOR              ║")
    print("╚══════════════════════════════════════════════════════╝")
    print("")

    log("Verificando dependências...")

    if not shutil.which('git'):
        log("ERRO: git não encontrado.")
        sys.exit(1)

    result = subprocess.run(['pacman', '-Q', 'base-devel'], capture_output=True)
    if result.returncode != 0:
        log("Instalando base-devel (ferramentas de compilação)...")
        subprocess.run(['sudo', 'pacman', '-S', '--noconfirm', 'base-devel'], check=True)

    if not shutil.which('python3'):
        log("ERRO: python3 não encontrado.")
        sys.exit(1)

    result = subprocess.run(['python3', '-m', 'pip', '--version'], capture_output=True)
    if result.returncode != 0:
        log("Instalando pip...")
        subprocess.run(['pacman', '-S', '--noconfirm', 'python-pip'], check=True)

    log("Preparando ambiente...")

    log("Garantindo que pyenv está instalado...")
    ensure_pyenv()

    log("Verificando/ Criando venv do bauh...")
    bauh_venv_path = os.path.expanduser('~/.local/share/bauh/venv')
    if not venv_exists():
        venv_python = create_bauh_venv()
    else:
        log("Venv já existe, usando existente.")
        venv_python = bauh_venv_path

    bauh_venv_bin = os.path.join(venv_python, 'bin')

    log("Desinstalando versão anterior...")
    subprocess.run(['python3', '-m', 'pip', 'uninstall', NAME, '-y', '--break-system-packages'],
                   capture_output=True)

    bauh_source = '/usr/local/share/bauh'
    
    log("Limpando ambiente anterior...")
    if os.path.exists(bauh_source):
        log(f"Removendo {bauh_source}...")
        subprocess.run(['rm', '-rf', bauh_source], check=False)

    os.makedirs(bauh_source, exist_ok=True)

    log("Copiando código fonte...")
    exclude = ['install.sh', 'installer.py', 'uninstall.sh', 'PKGBUILD', 'build', 'dist',
               f'{NAME}.egg-info', '*.egg-info', '__pycache__']
    source_dir = os.path.join(file_dir, 'bauh-modificado')
    for item in os.listdir(source_dir):
        if item in exclude or item.startswith('.'):
            continue
        src = os.path.join(source_dir, item)
        dst = os.path.join(bauh_source, item)
        if os.path.isdir(src):
            if os.path.exists(dst):
                shutil.rmtree(dst)
            shutil.copytree(src, dst)
        else:
            shutil.copy2(src, dst)

    user = os.getenv("SUDO_USER") or os.getenv("USER") or "cas"
    
    log("Ajustando permissões...")
    for root, dirs, files in os.walk(bauh_source):
        for d in dirs:
            os.chmod(os.path.join(root, d), 0o755)
        for f in files:
            os.chmod(os.path.join(root, f), 0o644)

    log(f"Ajustando owner para {user}...")
    subprocess.run(['chown', '-R', f'{user}:{user}', bauh_source])

    log("Instalando bauh no sistema (sem entry_points)...")
    subprocess.run([sys.executable, '-m', 'pip', 'install', '--break-system-packages', '--no-deps', bauh_source],
                   check=True)

    log("Criando wrappers em /usr/local/bin...")
    bauh_main = os.path.join(bauh_source, 'bauh', '__main__.py')
    bauh_bin_dir = '/usr/local/bin'
    venv_python = os.path.join(bauh_venv_bin, 'python')
    
    bauh_wrapper = f'''#!/bin/bash
exec {venv_python} -c "import sys; sys.path.insert(0, '/usr/local/share/bauh'); from bauh.app import main; main()" "$@"
'''
    with open(os.path.join(bauh_bin_dir, NAME), 'w') as f:
        f.write(bauh_wrapper)
    
    tray_wrapper = f'''#!/bin/bash
exec {venv_python} -c "import sys; sys.path.insert(0, '/usr/local/share/bauh'); from bauh.tray import new_tray_icon; from bauh.view.core.config import CoreConfigManager; import logging; logger = logging.getLogger('bauh-tray'); app, widget = new_tray_icon(CoreConfigManager().get_config(), logger); widget.show(); app.exec_()" "$@"
'''
    with open(os.path.join(bauh_bin_dir, f'{NAME}-tray'), 'w') as f:
        f.write(tray_wrapper)
    
    os.chmod(os.path.join(bauh_bin_dir, NAME), 0o755)
    os.chmod(os.path.join(bauh_bin_dir, f'{NAME}-tray'), 0o755)

    log("Instalando ícone e atalhos...")

    icon_sizes = ['16x16', '24x24', '32x32', '48x48', '64x64', '128x128', '256x256', '512x512']
    local_icon_png = os.path.join(file_dir, 'bauh-modificado', 'bauh', 'view', 'resources', 'img', 'bauh.png')
    local_icon_svg = os.path.join(file_dir, 'bauh-modificado', 'bauh', 'view', 'resources', 'img', 'bauh.svg')

    for size in icon_sizes:
        icon_dir = f'/usr/local/share/icons/hicolor/{size}/apps'
        os.makedirs(icon_dir, exist_ok=True)
        icon_path = os.path.join(icon_dir, f'{NAME}.png')
        if os.path.exists(local_icon_png):
            shutil.copy2(local_icon_png, icon_path)

    scalable_dir = '/usr/local/share/icons/hicolor/scalable/apps'
    os.makedirs(scalable_dir, exist_ok=True)
    if os.path.exists(local_icon_svg):
        shutil.copy2(local_icon_svg, os.path.join(scalable_dir, f'{NAME}.svg'))
        shutil.copy2(local_icon_svg, os.path.join(scalable_dir, f'{NAME}.png'))
    elif os.path.exists(local_icon_png):
        shutil.copy2(local_icon_png, os.path.join(scalable_dir, f'{NAME}.png'))

    apps_dir = '/usr/local/share/applications'
    os.makedirs(apps_dir, exist_ok=True)

    desktop_file = f'''[Desktop Entry]
Type=Application
Name={NAME}
Categories=System;
Comment=Install and remove applications
Exec={NAME}
Icon={NAME}
'''
    with open(os.path.join(apps_dir, f'{NAME}.desktop'), 'w') as f:
        f.write(desktop_file)

    tray_file = f'''[Desktop Entry]
Type=Application
Name=Bandeja
Categories=System;
Comment=Start {NAME} in tray mode
Exec={NAME}-tray
Icon={NAME}
'''
    with open(os.path.join(apps_dir, f'{NAME}-tray.desktop'), 'w') as f:
        f.write(tray_file)

    subprocess.run(['update-desktop-database', apps_dir],
                   capture_output=True)

    subprocess.run(['gtk-update-icon-cache', '-f', '/usr/local/share/icons/hicolor'],
                   capture_output=True)

    print("")
    print("╔══════════════════════════════════════════════════════╗")
    print("║           INSTALAÇÃO CONCLUÍDA!                      ║")
    print("╚══════════════════════════════════════════════════════╝")
    print("")
    print(f"Execute '{NAME}' para iniciar.")
    print("")


if __name__ == '__main__':
    main()
