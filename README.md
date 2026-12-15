# Quiet Theme

*Um tema GTK escuro e tranquilo.*

Superfícies escuras e sólidas, espaçamento confortável e visual plano para GTK 3 e GTK 4/libadwaita. Funciona em qualquer desktop, incluindo Hyprland e GNOME. Versão atual: **0.3.0**.

## Estrutura

| Pasta | Módulo | Obrigatório |
| --- | --- | --- |
| [`gtk/`](gtk/) | Núcleo: o próprio tema (`index.theme`, `gtk-3.0/`, `gtk-4.0/`). | Sim |
| [`gnome/`](gnome/README.md) | Tema do GNOME Shell 50.x. | Não |
| [`nix/`](nix/README.md) | Pacote e módulo do Home Manager (alternativa ao `install.sh`). | Não |
| [`noctalia/`](noctalia/README.md) | Paleta para o Noctalia. | Não |
| [`steam/`](steam/README.md) | CSS para a Steam via AdwSteamGtk. | Não |

Também há `docs/` (diretrizes de design) e `licenses/`.

## Instalar o núcleo

```bash
sh install.sh             # instala
sh install.sh uninstall   # remove
```

O script:

1. copia `gtk/` para `~/.local/share/themes/Quiet`;
2. acrescenta um import do CSS do GTK 4 no topo de `~/.config/gtk-4.0/gtk.css`, preservando o conteúdo existente;
3. seleciona o tema do GTK 3 e a preferência escura pelo `gsettings` (quando o dconf estiver disponível) e cria `~/.config/gtk-3.0/settings.ini` se ele não existir.

A remoção desfaz só o que o script criou e preserva edições posteriores. A preferência escura continua como está. Reabra os aplicativos para carregar o CSS.

Quem instalou a versão 0.2.0, com o nome antigo `Oxocarbon`, não precisa fazer nada: o `install.sh` remove a instalação antiga e instala a nova. Quem instalou a 0.1.0 (scripts em Python) precisa remover a instalação antiga primeiro; o `install.sh` avisa e mostra o comando.

## No Hyprland

- **Modo escuro no libadwaita:** os apps leem a preferência pelo portal de configurações. O `xdg-desktop-portal-hyprland` não oferece essa interface; instale também o `xdg-desktop-portal-gtk`.
- **Cantos:** as janelas GTK usam raio de 12 px. Use o mesmo valor no `~/.config/hypr/hyprland.lua`, dentro de `hl.config({ decoration = { rounding = 12 } })`, para os cantos baterem.
- **Cor de destaque:** o libadwaita lê o destaque pelo mesmo portal; quando nenhum portal informa, usa o azul padrão.

## Apps Flatpak

Depois de instalar o núcleo, libere a leitura do tema e importe o CSS do GTK 3 (o GTK 4 já recebe o import pelo `install.sh`):

```bash
flatpak override --user \
  --filesystem=xdg-config/gtk-3.0:ro \
  --filesystem=xdg-config/gtk-4.0:ro \
  --filesystem=xdg-data/themes/Quiet:ro
printf '@import url("file://%s/.local/share/themes/Quiet/gtk-3.0/gtk.css");\n' \
  "$HOME" >> ~/.config/gtk-3.0/gtk.css
```

Para desfazer, apague essa linha de `~/.config/gtk-3.0/gtk.css` e as três entradas de `~/.local/share/flatpak/overrides/global`. Não use `flatpak override --user --reset`, que apaga também outras permissões globais.

## Design

O fundo compartilhado usa `#161616`; cabeçalhos e menus usam `#262626`; cartões e seleções neutras usam `#393939`. A maioria dos cantos tem raio de 12 px. Os controles acompanham a cor de destaque do sistema; cores semânticas e imagens dos aplicativos preservam seu significado. Para apps fora do GTK, como o Kitty, as diretrizes definem a paleta **Frio luminoso** (seção 2.5); ela não é aplicada ao tema. Detalhes nas [diretrizes em inglês](docs/guidelines.md). Instruções para agentes: [docs/agents.md](docs/agents.md).

O nome público é **Quiet Theme** e o nome interno do tema é `Quiet` (até a versão 0.2.0 era `Oxocarbon`).

## Licenças

[MIT](licenses/MIT) para o código original, [LGPL-2.1](licenses/LGPL-2.1) para os estilos derivados e [aviso do GNOME Shell](licenses/GNOME-Shell-COPYING) para o CSS gerado pelo módulo GNOME.
