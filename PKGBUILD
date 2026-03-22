# Maintainer: Seu Nome <seu@email.com>
pkgname=bauh-pyenv
pkgver=0.10.7
_pkgver_mod="mod1"
pkgrel=1
pkgdesc="Graphical interface to manage Linux applications (AppImage, Arch / AUR, Flatpak, Snap and Web) - Modificado com Python 3.10 via pyenv"
arch=('x86_64')
url="https://github.com/SEU_USUARIO/bauh"
license=('Zlib')
depends=('git' 'python')
optdepends=('python-pyqt5' 'qt5-base' 'python-requests' 'python-yaml' 'python-dateutil')
makedepends=('python-setuptools')
source=("git+https://github.com/vinifmor/bauh.git#branch=master")
sha256sums=('SKIP')

pkgver() {
  cd "$srcdir/bauh"
  git describe --tags --abbrev=0 2>/dev/null || echo "$pkgver"
}

prepare() {
  cd "$srcdir/bauh"
}

build() {
  cd "$srcdir/bauh"
  python setup.py build
}

package() {
  cd "$srcdir/bauh"
  
  python setup.py install --root="$pkgdir" --optimize=2
  
  install -Dm644 "$srcdir/bauh/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  
  install -Dm644 "$srcdir/bauh/bauh/desktop/bauh.desktop" "$pkgdir/usr/share/applications/bauh.desktop"
  
  install -Dm644 "$srcdir/bauh/bauh/desktop/bauh-tray.desktop" "$pkgdir/usr/share/applications/bauh-tray.desktop"
}
