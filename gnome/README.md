# Módulo GNOME Shell

Opcional. Aplica as superfícies Quiet no GNOME Shell 50.x (menus, configurações rápidas, notificações, OSD e ArcMenu). Fora do GNOME, ignore esta pasta.

- `shell.css`: ajustes editáveis do Shell.
- `build.py`: gera o CSS final a partir do tema do Shell instalado e o grava em `~/.local/share/themes/Oxocarbon/gnome-shell/`.

O CSS gerado depende da versão exata do Shell instalado, por isso não fica no repositório. Gere de novo depois de atualizar o GNOME.

## Instalar

Requer GNOME Shell 50.x, Python 3 com PyGObject e a extensão **User Themes** ativa.

```bash
sh install.sh                 # núcleo GTK (obrigatório)
python3 gnome/build.py       # CSS do Shell
gsettings set org.gnome.shell.extensions.user-theme name 'Oxocarbon'
```

Se o Shell não atualizar, encerre a sessão e entre de novo. Reinstalar o núcleo recria a pasta do tema; rode `gnome/build.py` outra vez depois disso.

## Remover

```bash
gsettings reset org.gnome.shell.extensions.user-theme name
sh install.sh uninstall       # remove também a pasta gnome-shell/
```

## Ajustes das diretrizes (manuais)

Estes ajustes antes ficavam em `scripts/preferences.py`. Aplique só os que se encaixam no seu desktop:

```bash
# Ícones Adwaita completos
gsettings set org.gnome.desktop.interface icon-theme 'Adwaita'

# ArcMenu segue o tema do Shell
gsettings --schemadir ~/.local/share/gnome-shell/extensions/arcmenu@arcmenu.com/schemas \
  set org.gnome.shell.extensions.arcmenu override-menu-theme false
```

No Rounded Window Corners Reborn, ajuste pelas preferências da extensão: raio de 12 px, borda 0 e opacidade das sombras 0.
