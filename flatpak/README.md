# Módulo Flatpak

Opcional. Leva o tema aos aplicativos GTK em Flatpak. Funciona em qualquer desktop. Instale o núcleo antes (`sh install.sh`).

## Ativar

```bash
# Leitura da configuração GTK e do tema instalado, para todos os Flatpaks do usuário
flatpak override --user \
  --filesystem=xdg-config/gtk-3.0:ro \
  --filesystem=xdg-config/gtk-4.0:ro \
  --filesystem=xdg-data/themes/Oxocarbon:ro

# GTK 3 em Flatpak não enxerga ~/.local/share/themes: importe o CSS diretamente
mkdir -p ~/.config/gtk-3.0
printf '/* Quiet Theme: Flatpak import */\n@import url("file://%s/.local/share/themes/Oxocarbon/gtk-3.0/gtk.css");\n' \
  "$HOME" >> ~/.config/gtk-3.0/gtk.css
```

O GTK 4 já recebe o import pelo `install.sh`. Feche e reabra os aplicativos.

## Remover

Apague as duas linhas `Quiet Theme: Flatpak import` de `~/.config/gtk-3.0/gtk.css` e remova as três entradas `filesystems` acrescentadas em `~/.local/share/flatpak/overrides/global`. Não use `flatpak override --user --reset`: isso apaga também permissões globais que não são do tema.

Runtimes e estilos próprios dos aplicativos podem gerar diferenças. Aplicativos Qt e Electron usam outros mecanismos de aparência. Consulte a [integração do Flatpak com o desktop](https://docs.flatpak.org/en/latest/desktop-integration.html#theming).
