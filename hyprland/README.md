# Módulo Hyprland

Opcional. Leva a paleta Prisma noturno às janelas do Hyprland: borda ativa violeta `#AB65FF`, borda inativa `#393939` e cantos de 12 px, iguais aos das janelas GTK.

## Ativar

```bash
cp hyprland/quiet.conf ~/.config/hypr/
echo 'source = ~/.config/hypr/quiet.conf' >> ~/.config/hypr/hyprland.conf
```

O Hyprland recarrega a configuração ao salvar. Valores definidos depois da linha `source` têm prioridade; para o tema valer, ela deve ficar depois dos seus blocos `general`, `group` e `decoration`, ou esses valores devem sair de lá.

Para uma borda em degradê com as duas cores principais da paleta, troque a borda ativa por:

```ini
col.active_border = rgb(ab65ff) rgb(00e0b8) 45deg
```

## Remover

Apague a linha `source` do `hyprland.conf` e o arquivo `~/.config/hypr/quiet.conf`.

## Apps

- GTK 3/4: use o núcleo (`sh install.sh`). No Hyprland, instale também o `xdg-desktop-portal-gtk` para o modo escuro chegar ao libadwaita.
- Kitty: módulo [`kitty/`](../kitty/README.md).
- Steam: módulo [`steam/`](../steam/README.md).
