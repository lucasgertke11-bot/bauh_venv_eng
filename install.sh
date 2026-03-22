#!/bin/bash

set -e

# ===========================================
# BAUH MODIFICADO - INSTALADOR AUTOMÁTICO
# ===========================================
# Suporta instalação via:
#   1. Download direto: curl -sSL URL | bash
#   2. Clone local: ./install.sh
# ===========================================

GITHUB_REPO="lucasgertke11-bot/bauh_venv"
PYTHON_VERSION="3.10.13"
BAUH_NAME="bauh"

# Cores
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m'

log() {
    echo -e "${GREEN}[instalador]${NC} $1"
}

warn() {
    echo -e "${YELLOW}[aviso]${NC} $1"
}

error() {
    echo -e "${RED}[erro]${NC} $1"
}

header() {
    echo ""
    echo -e "${BLUE}╔══════════════════════════════════════════════════════╗${NC}"
    echo -e "${BLUE}║           BAUH MODIFICADO - INSTALADOR             ║${NC}"
    echo -e "${BLUE}╚══════════════════════════════════════════════════════╝${NC}"
    echo ""
}

# Detecta se está sendo executado via stdin (curl)
is_stdin_install() {
    [ ! -t 0 ]
}

# Detecta o diretório do instalador
get_install_dir() {
    if is_stdin_install; then
        # Executando via curl - cria diretório temporário
        echo "/tmp/bauh-install-$(date +%s)"
    else
        # Executando localmente - usa diretório atual
        cd "$(dirname "$0")" && pwd
    fi
}

# Baixa arquivos do GitHub
download_from_github() {
    local install_dir="$1"
    local base_url="https://raw.githubusercontent.com/$GITHUB_REPO/main/bauh-modificado"
    
    log "Baixando arquivos do GitHub..."
    
    mkdir -p "$install_dir"
    
    # Baixa installer.py
    if ! curl -sSL "https://raw.githubusercontent.com/$GITHUB_REPO/main/installer.py" -o "$install_dir/installer.py"; then
        error "Falha ao baixar installer.py"
        exit 1
    fi
    
    # Baixa o diretório bauh-modificado
    log "Baixando código fonte..."
    
    local files=(
        "requirements.txt"
        "setup.py"
        "setup.cfg"
        "PKGBUILD"
        "LICENSE"
    )
    
    for file in "${files[@]}"; do
        if ! curl -sSL "https://raw.githubusercontent.com/$GITHUB_REPO/main/$file" -o "$install_dir/$file" 2>/dev/null; then
            warn "Arquivo $file não encontrado, ignorando..."
        fi
    done
    
    # Baixa o diretório bauh (código fonte completo)
    log "Baixando código fonte do bauh..."
    mkdir -p "$install_dir/bauh-modificado"
    
    # Usa git clone se disponível (mais confiável)
    if command -v git &> /dev/null; then
        git clone --depth 1 "https://github.com/$GITHUB_REPO.git" "$install_dir/temp-repo" 2>/dev/null || true
        if [ -d "$install_dir/temp-repo/bauh-modificado/bauh" ]; then
            cp -r "$install_dir/temp-repo/bauh-modificado/bauh" "$install_dir/bauh-modificado/"
            rm -rf "$install_dir/temp-repo"
        fi
    fi
    
    echo "$install_dir"
}

# Verifica dependências do sistema
check_dependencies() {
    log "Verificando dependências..."
    
    # Verifica git
    if ! command -v git &> /dev/null; then
        warn "git não encontrado. Tentando instalar..."
        if command -v pacman &> /dev/null; then
            sudo pacman -S --noconfirm git
        elif command -v apt-get &> /dev/null; then
            sudo apt-get install -y git
        else
            error "Não foi possível instalar git automaticamente. Por favor, instale-o manualmente."
            exit 1
        fi
    fi
    
    # Verifica python3
    if ! command -v python3 &> /dev/null; then
        error "python3 não encontrado. Por favor, instale-o."
        exit 1
    fi
    
    # Verifica pip
    if ! python3 -m pip --version &> /dev/null; then
        warn "pip não encontrado. Tentando instalar..."
        if command -v pacman &> /dev/null; then
            sudo pacman -S --noconfirm python-pip
        elif command -v apt-get &> /dev/null; then
            sudo apt-get install -y python3-pip
        fi
    fi
    
    # Verifica base-devel (Arch)
    if command -v pacman &> /dev/null; then
        if ! pacman -Q base-devel &> /dev/null 2>&1; then
            warn "base-devel não está completo. Instalando..."
            sudo pacman -S --noconfirm base-devel
        fi
    fi
}

# Verifica/Instala pyenv
ensure_pyenv() {
    log "Verificando pyenv..."
    
    local pyenv_root="${PYENV_ROOT:-$HOME/.pyenv}"
    local pyenv_bin="$pyenv_root/bin"
    
    if [ -f "$pyenv_bin/pyenv" ]; then
        log "pyenv já está instalado"
        return 0
    fi
    
    log "Instalando pyenv..."
    
    # Baixa e executa script de instalação do pyenv
    local install_script="$HOME/.pyenv-install.sh"
    curl -sSL https://pyenv.run -o "$install_script"
    
    export PYENV_ROOT="$pyenv_root"
    export PATH="$pyenv_bin:$PATH"
    
    bash "$install_script"
    
    rm -f "$install_script"
    
    # Adiciona ao PATH permanentemente
    if ! grep -q 'pyenv' "$HOME/.bashrc" 2>/dev/null; then
        echo '' >> "$HOME/.bashrc"
        echo '# pyenv' >> "$HOME/.bashrc"
        echo 'export PYENV_ROOT="$HOME/.pyenv"' >> "$HOME/.bashrc"
        echo 'export PATH="$PYENV_ROOT/bin:$PATH"' >> "$HOME/.bashrc"
        echo 'eval "$(pyenv init -)"' >> "$HOME/.bashrc"
    fi
    
    log "pyenv instalado com sucesso!"
}

# Executa o instalador principal
run_installer() {
    local install_dir="$1"
    
    log "Executando instalador..."
    
    cd "$install_dir"
    
    if [ -f "installer.py" ]; then
        sudo python3 installer.py
    else
        error "installer.py não encontrado em $install_dir"
        exit 1
    fi
}

# Limpa arquivos temporários
cleanup() {
    local install_dir="$1"
    
    if [[ "$install_dir" == /tmp/bauh-install-* ]]; then
        log "Limpando arquivos temporários..."
        rm -rf "$install_dir"
    fi
}

# Função principal
main() {
    header
    
    local install_dir
    
    if is_stdin_install; then
        # Instalação via curl
        install_dir=$(get_install_dir)
        download_from_github "$install_dir"
    else
        # Instalação local
        install_dir=$(get_install_dir)
    fi
    
    trap "cleanup '$install_dir'" EXIT
    
    check_dependencies
    ensure_pyenv
    run_installer "$install_dir"
    
    echo ""
    echo -e "${GREEN}╔══════════════════════════════════════════════════════╗${NC}"
    echo -e "${GREEN}║           INSTALAÇÃO CONCLUÍDA!                       ║${NC}"
    echo -e "${GREEN}╚══════════════════════════════════════════════════════╝${NC}"
    echo ""
    echo -e "Execute ${YELLOW}'bauh'${NC} para iniciar o aplicativo."
    echo -e "Execute ${YELLOW}'bauh-tray'${NC} para iniciar em modo bandeja."
    echo ""
}

# Executa
main
