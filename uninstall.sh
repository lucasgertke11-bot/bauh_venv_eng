#!/bin/bash

set -e

echo "=============================================="
echo "  BAUH MODIFICADO - DESINSTALADOR"
echo "=============================================="
echo ""

echo "[desinstalador] Removendo bauh..."
rm -f /usr/local/bin/bauh
rm -f /usr/local/bin/bauh-tray

echo "[desinstalador] Removendo código fonte..."
rm -rf /usr/local/share/bauh

echo "[desinstalador] Removendo atalhos..."
rm -f /usr/local/share/applications/bauh.desktop
rm -f /usr/local/share/applications/bauh-tray.desktop

echo "[desinstalador] Removendo ícones..."
rm -f /usr/local/share/icons/hicolor/48x48/apps/bauh.png
rm -f /usr/local/share/icons/hicolor/scalable/apps/bauh.svg

echo "[desinstalador] Removendo venv..."
rm -rf ~/.local/share/bauh

echo "[desinstalador] Removendo configurações..."
rm -rf ~/.config/bauh

echo "[desinstalador] Removendo pyenv (se existir)..."
if [ -d ~/.pyenv ] && [ -z "$(ls -A ~/.pyenv/versions 2>/dev/null)" ]; then
    rm -rf ~/.pyenv
fi

echo "[desinstalador] Atualizando cache de ícones..."
gtk-update-icon-cache -f /usr/local/share/icons/hicolor 2>/dev/null || true

echo "[desinstalador] Atualizando banco de desktop..."
update-desktop-database /usr/local/share/applications 2>/dev/null || true

echo ""
echo "=============================================="
echo "  DESINSTALAÇÃO CONCLUÍDA!"
echo "=============================================="
echo ""