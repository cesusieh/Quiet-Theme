{
  lib,
  stdenvNoCC,
}:

stdenvNoCC.mkDerivation {
  pname = "quiet-gtk-theme";
  version = "0.1.0";

  src = lib.fileset.toSource {
    root = ../.;
    fileset = lib.fileset.unions [
      ../src/gtk3.css
      ../src/gtk4.css
      ../build/Oxocarbon/index.theme
      ../licenses/MIT
      ../licenses/LGPL-2.1
    ];
  };

  dontBuild = true;

  installPhase = ''
    runHook preInstall

    theme="$out/share/themes/Oxocarbon"
    install -Dm644 src/gtk3.css "$theme/gtk-3.0/gtk.css"
    install -Dm644 src/gtk3.css "$theme/gtk-3.0/gtk-dark.css"
    install -Dm644 src/gtk4.css "$theme/gtk-4.0/gtk.css"
    install -Dm644 src/gtk4.css "$theme/gtk-4.0/gtk-dark.css"
    install -Dm644 build/Oxocarbon/index.theme "$theme/index.theme"

    install -Dm644 licenses/MIT "$out/share/licenses/quiet-theme/MIT"
    install -Dm644 licenses/LGPL-2.1 "$out/share/licenses/quiet-theme/LGPL-2.1"

    runHook postInstall
  '';

  meta = {
    description = "Quiet Theme resources for GTK 3 and GTK 4";
    homepage = "https://github.com/cesusieh/quiet-theme";
    license = with lib.licenses; [
      mit
      lgpl21Only
    ];
    platforms = lib.platforms.linux;
  };
}
