{
  lib,
  stdenvNoCC,
}:

stdenvNoCC.mkDerivation {
  pname = "quiet-gtk-theme";
  version = "0.2.0";

  src = lib.fileset.toSource {
    root = ../.;
    fileset = lib.fileset.unions [
      ../gtk
      ../licenses/MIT
      ../licenses/LGPL-2.1
    ];
  };

  dontBuild = true;

  installPhase = ''
    runHook preInstall

    mkdir -p "$out/share/themes/Oxocarbon"
    cp -R gtk/. "$out/share/themes/Oxocarbon/"

    install -Dm644 licenses/MIT "$out/share/licenses/quiet-theme/MIT"
    install -Dm644 licenses/LGPL-2.1 "$out/share/licenses/quiet-theme/LGPL-2.1"

    runHook postInstall
  '';

  meta = {
    description = "Quiet Theme resources for GTK 3 and GTK 4";
    homepage = "https://github.com/cesusieh/Quiet-Theme";
    license = with lib.licenses; [
      mit
      lgpl21Only
    ];
    platforms = lib.platforms.linux;
  };
}
