# bauh-modificado

<div align="center">

![Logo](./bauh/view/resources/img/bauh.png)

**Gerenciador gráfico de pacotes para Linux - Modificado para Python 3.10 via pyenv**

[![Licença](https://img.shields.io/badge/Licen%C3%A7a-Zlib-brightgreen)](LICENSE)
[![Python](https://img.shields.io/badge/Python-3.10-blue)](https://www.python.org/)

</div>

---

## 📋 Índice

- [Sobre o Projeto](#-sobre-o-projeto)
- [Por que foi modificado?](#-por-que-foi-modificado)
- [Características](#-características)
- [Instalação Automática (Recomendado)](#-instala%C3%A7%C3%A3o-autom%C3%A1tica)
- [Instalação Manual](#-instala%C3%A7%C3%A3o-manual)
- [Uso](#-uso)
- [Suporte](#-suporte)
- [Licença](#-licen%C3%A7a)

---

## 📖 Sobre o Projeto

**bauh-modificado** é uma versão modificada do [bauh](https://github.com/vinifmor/bauh), um gerenciador gráfico de pacotes/aplicativos para Linux.

### O que ele faz?

É uma interface visual que permite gerenciar seus pacotes e aplicativos Linux de forma fácil, sem precisar usar linha de comando.

---

## 🤔 Por que foi modificado?

O bauh original funciona perfeitamente com **Python 3.10 e 3.11**, porém o **Arch Linux** já está na versão **Python 3.14**, o que causa **incompatibilidade** e o aplicativo simplesmente **não inicia**.

### A solução

Este projeto resolve o problema criando um **ambiente virtual isolado** usando **pyenv** com **Python 3.10**, garantindo:
- ✅ Compatibilidade total com Arch Linux
- ✅ Nenhum conflito com o Python do sistema
- ✅ Instalação automática de todas as dependências
- ✅ Atualizações fáceis

---

## ✨ Características

| Recurso | Descrição |
|---------|-----------|
| 🎨 **Interface Gráfica** | Design moderno e intuitivo |
| 📦 **Multi-formato** | Suporte a AppImage, Arch/AUR, Flatpak, Snap e Web Apps |
| 🔄 **Atualizações** | Verifica e instala atualizações de forma visual |
| 💾 **Backup** | Integração com Timeshift para backup antes de alterações |
| 🖥️ **Modo Bandeja** | Funciona em segundo plano na bandeja do sistema |
| 🧹 **Cache Inteligente** | Dados em cache para inicialização rápida |
| 🌍 **Tradução** | Suporte a múltiplos idiomas |
| 🎨 **Temas** | Temas claros e escuros customizáveis |

### Formatos suportados

- **AppImage** - Aplicativos portáteis
- **Arch packages / AUR** - Pacotes do Arch Linux
- **Flatpak** - Empacotamento universal
- **Snap** - Pacotes Snap
- **Web Apps** - Aplicações web convertidas em desktop

---

## ⚡ Instalação Automática (Recomendado)

### Uma linha (execute como usuário normal):

```bash
curl -sSL https://raw.githubusercontent.com/lucasgertke11-bot/bauh_venv/main/install.sh | bash
```

> ⚠️ **Importante:** Substitua `lucasgertke11-bot` pelo seu nome de usuário do GitHub.

### Ou clone e execute:

```bash
git clone https://github.com/lucasgertke11-bot/bauh-modificado.git
cd bauh-modificado
chmod +x install.sh
./install.sh
```

### O que a instalação automática faz:

1. ✅ Verifica e instala dependências do sistema (git, base-devel)
2. ✅ Instala o pyenv (se necessário)
3. ✅ Instala Python 3.10.13 via pyenv
4. ✅ Cria ambiente virtual isolado
5. ✅ Instala todas as dependências do bauh
6. ✅ Copia arquivos para `/usr/local/share/bauh`
7. ✅ Cria atalhos no menu do sistema
8. ✅ Instala ícones

---

## 📖 Instalação Manual

Se preferir instalar manualmente:

### 1. Instale as dependências do sistema:

```bash
sudo pacman -S --needed git python python-pip base-devel
```

### 2. Clone o repositório:

```bash
git clone https://github.com/lucasgertke11-bot/bauh-modificado.git
cd bauh-modificado
```

### 3. Execute o instalador:

```bash
sudo python3 installer.py
```

---

## 🚀 Uso

### Iniciar o aplicativo:

```bash
bauh
```

### Iniciar em modo bandeja (segundo plano):

```bash
bauh-tray
```

### Verificar atualizações:

```bash
bauh-cli updates
```

### Ver ajuda:

```bash
bauh --help
```

### Opções disponíveis:

| Opção | Descrição |
|-------|-----------|
| `--tray` | Inicia minimizado na bandeja do sistema |
| `--settings` | Abre apenas as configurações |
| `--logs` | Habilita logs para debugging |
| `--offline` | Modo offline |
| `--suggestions` | Força carregamento de sugestões |

---

## 📁 Estrutura de Arquivos

Após a instalação, os arquivos são organizados assim:

```
/usr/local/share/bauh/          # Código fonte
~/.local/share/bauh/venv/       # Ambiente virtual Python
~/.config/bauh/                 # Configurações do usuário
~/.cache/bauh/                  # Cache e dados temporários
/usr/local/bin/bauh             # Atalho principal
/usr/local/bin/bauh-tray        # Atalho modo bandeja
```

---

## ⚙️ Configurações

As configurações ficam em `~/.config/bauh/config.yml`.

### Exemplos de configuração:

```yaml
download:
  icons: true                    # Baixar ícones
  multithreaded: true             # Download multithread

ui:
  theme: 'light'                  # Tema: light ou dark
  scale_factor: 1.0              # Escala da interface

updates:
  check_interval: 5              # Intervalo de verificação (minutos)

backup:
  enabled: true                  # Backup com Timeshift
```

---

## 🔧 Solução de Problemas

### "bauh: comando não encontrado"

Reinicie o terminal ou execute:

```bash
source ~/.bashrc
```

### Problemas com pyenv

```bash
export PYENV_ROOT="$HOME/.pyenv"
export PATH="$PYENV_ROOT/bin:$PATH"
eval "$(pyenv init -)"
```

### Reinstalar completamente:

```bash
# Desinstala versão anterior
bauh --reset

# Limpa ambiente
rm -rf ~/.local/share/bauh

# Executa instalador novamente
sudo python3 /caminho/para/installer.py
```

---

## 📝 Desinstalação

```bash
# Remove arquivos de configuração e cache
bauh --reset

# Remove instalação do sistema
sudo pip uninstall bauh -y

# Remove arquivos do sistema
sudo rm -rf /usr/local/share/bauh
sudo rm /usr/local/bin/bauh
sudo rm /usr/local/bin/bauh-tray
sudo rm /usr/local/share/applications/bauh.desktop
sudo rm /usr/local/share/applications/bauh-tray.desktop
sudo rm /usr/local/share/icons/hicolor/*/apps/bauh.*
```

---

## 🤝 Contribuir

1. Fork este repositório
2. Crie uma branch para sua feature (`git checkout -b feature/nova-feature`)
3. Commit suas mudanças (`git commit -m 'Adiciona nova feature'`)
4. Push para a branch (`git push origin feature/nova-feature`)
5. Abra um Pull Request

---

## 📄 Licença

Este projeto está sob a licença Zlib. Veja o arquivo [LICENSE](LICENSE) para mais detalhes.

---

## 🙏 Créditos

- **bauh original**: [vinifmor/bauh](https://github.com/vinifmor/bauh)
- **Autor do bauh-modificado**: [lucasgertke11-bot](https://github.com/lucasgertke11-bot)

---

## ⭐ Mostre seu apoio

Se este projeto te ajudou, deixe uma ⭐!

---

<div align="center">

Feito com ❤️ para a comunidade Arch Linux

</div>
