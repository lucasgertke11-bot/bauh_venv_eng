# bauh-modificado

<div align="center">

![Logo](./bauh/view/resources/img/bauh.png)

**Graphical package manager for Linux - Modified for Python 3.10 via pyenv**

[![License](https://img.shields.io/badge/License-Zlib-brightgreen)](LICENSE)
[![Python](https://img.shields.io/badge/Python-3.10-blue)](https://www.python.org/)

</div>

---

## 📋 Table of Contents

- [About the Project](#-about-the-project)
- [Why was it modified?](#-why-was-it-modified)
- [Features](#-features)
- [Automatic Installation (Recommended)](#-automatic-installation-recommended)
- [Manual Installation](#-manual-installation)
- [Usage](#-usage)
- [Uninstallation](#-uninstallation)
- [Troubleshooting](#-troubleshooting)
- [License](#-license)

---

## 📖 About the Project

**bauh-modificado** is a modified version of [bauh](https://github.com/vinifmor/bauh), a graphical interface for managing your Linux software (packages/applications).

### What does it do?

It's a visual interface that allows you to manage your Linux packages and applications easily, without using the command line.

---

## 🤔 Why was it modified?

The original bauh works perfectly with **Python 3.10 and 3.11**, but **Arch Linux** is now on **Python 3.14**, which causes **incompatibility** and the application simply **doesn't start**.

### The solution

This project solves the problem by creating an **isolated virtual environment** using **pyenv** with **Python 3.10**, ensuring:
- ✅ Full compatibility with Arch Linux
- ✅ No conflicts with system Python
- ✅ Automatic installation of all dependencies
- ✅ Easy updates

---

## ✨ Features

| Feature | Description |
|---------|-------------|
| 🎨 **Graphical Interface** | Modern and intuitive design |
| 📦 **Multi-format** | Support for AppImage, Arch/AUR, Flatpak, Snap and Web Apps |
| 🔄 **Updates** | Check and install updates visually |
| 💾 **Backup** | Integration with Timeshift for backup before changes |
| 🖥️ **Tray Mode** | Runs in background in system tray |
| 🧹 **Smart Cache** | Cached data for fast initialization |
| 🌍 **Translation** | Support for multiple languages |
| 🎨 **Themes** | Customizable light and dark themes |

### Supported formats

- **AppImage** - Portable applications
- **Arch packages / AUR** - Arch Linux packages
- **Flatpak** - Universal packaging
- **Snap** - Snap packages
- **Web Apps** - Web applications converted to desktop

---

## ⚡ Automatic Installation (Recommended)

### One line (run as normal user):

```bash
curl -sSL https://raw.githubusercontent.com/lucasgertke11-bot/bauh-modificado/main/install.sh | bash
```

> ⚠️ **Important:** Replace `lucasgertke11-bot` with your GitHub username.

### Or clone and run:

```bash
git clone https://github.com/lucasgertke11-bot/bauh-modificado.git
cd bauh-modificado
chmod +x install.sh
./install.sh
```

### What automatic installation does:

1. ✅ Checks and installs system dependencies (git, base-devel)
2. ✅ Installs pyenv (if needed)
3. ✅ Installs Python 3.10.13 via pyenv
4. ✅ Creates isolated virtual environment
5. ✅ Installs all bauh dependencies
6. ✅ Copies files to `/usr/local/share/bauh`
7. ✅ Creates shortcuts in system menu
8. ✅ Installs icons

---

## 📖 Manual Installation

If you prefer to install manually:

### 1. Install system dependencies:

```bash
sudo pacman -S --needed git python python-pip base-devel
```

### 2. Clone the repository:

```bash
git clone https://github.com/lucasgertke11-bot/bauh-modificado.git
cd bauh-modificado
```

### 3. Run the installer:

```bash
sudo python3 installer.py
```

---

## 🚀 Usage

### Start the application:

```bash
bauh
```

### Start in tray mode (background):

```bash
bauh-tray
```

### Check for updates:

```bash
bauh-cli updates
```

### View help:

```bash
bauh --help
```

### Available options:

| Option | Description |
|--------|-------------|
| `--tray` | Start minimized in system tray |
| `--settings` | Open only settings |
| `--logs` | Enable logs for debugging |
| `--offline` | Offline mode |
| `--suggestions` | Force loading suggestions |

---

## 📁 File Structure

After installation, files are organized like this:

```
/usr/local/share/bauh/          # Source code
~/.local/share/bauh/venv/       # Python virtual environment
~/.config/bauh/                 # User configurations
~/.cache/bauh/                  # Cache and temporary data
/usr/local/bin/bauh             # Main shortcut
/usr/local/bin/bauh-tray        # Tray mode shortcut
```

---

## ⚙️ Configuration

Settings are in `~/.config/bauh/config.yml`.

### Configuration examples:

```yaml
download:
  icons: true                    # Download icons
  multithreaded: true            # Multithreaded download

ui:
  theme: 'light'                 # Theme: light or dark
  scale_factor: 1.0              # Interface scale

updates:
  check_interval: 5              # Check interval (minutes)

backup:
  enabled: true                  # Backup with Timeshift
```

---

## 🔧 Troubleshooting

### "bauh: command not found"

Restart your terminal or run:

```bash
source ~/.bashrc
```

### Problems with pyenv

```bash
export PYENV_ROOT="$HOME/.pyenv"
export PATH="$PYENV_ROOT/bin:$PATH"
eval "$(pyenv init -)"
```

### Completely reinstall:

```bash
# Uninstall previous version
bauh --reset

# Clean environment
rm -rf ~/.local/share/bauh

# Run installer again
sudo python3 /path/to/installer.py
```

---

## 📝 Uninstallation

```bash
# Remove configuration and cache files
bauh --reset

# Remove system installation
sudo pip uninstall bauh -y

# Remove system files
sudo rm -rf /usr/local/share/bauh
sudo rm /usr/local/bin/bauh
sudo rm /usr/local/bin/bauh-tray
sudo rm /usr/local/share/applications/bauh.desktop
sudo rm /usr/local/share/applications/bauh-tray.desktop
sudo rm /usr/local/share/icons/hicolor/*/apps/bauh.*
```

---

## 🤝 Contributing

1. Fork this repository
2. Create a branch for your feature (`git checkout -b feature/new-feature`)
3. Commit your changes (`git commit -m 'Add new feature'`)
4. Push to the branch (`git push origin feature/new-feature`)
5. Open a Pull Request

---

## 📄 License

This project is under the Zlib license. See the [LICENSE](LICENSE) file for more details.

---

## 🙏 Credits

- **Original bauh**: [vinifmor/bauh](https://github.com/vinifmor/bauh)
- **bauh-modificado author**: [lucasgertke11-bot](https://github.com/lucasgertke11-bot)

---

## ⭐ Show your support

If this project helped you, leave a ⭐!

---

<div align="center">

Made with ❤️ for the Arch Linux community

</div>
