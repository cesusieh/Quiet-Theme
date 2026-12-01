# Quiet Theme

*Um tema GTK escuro e tranquilo.*

Superfícies escuras e sólidas, espaçamento confortável, visual plano e a paleta **Prisma noturno** como cor de destaque, para GTK 3, GTK 4/libadwaita e apps integrados. Funciona em qualquer desktop, incluindo Hyprland e GNOME. Versão atual: **0.3.0**.

## Paleta

| Papel | Cor | Uso |
| --- | --- | --- |
| Destaque | `#AB65FF` | Botões principais, switches, caixas marcadas, progresso, seleção de texto, cursor e bordas ativas. |
| Texto sobre o destaque | `#161616` | Rótulos dentro de botões e preenchimentos violeta. |
| Destaque como texto | `#CB9BFF` | Links, ícones e texto de destaque sobre as superfícies. |
| Secundária | `#00E0B8` | Seleção e links no terminal. |
| Terciária | `#FF4FA3` | Marcações no terminal. |

O destaque é fixo: o tema não segue mais a cor de destaque do sistema.

## Estrutura

| Pasta | Módulo | Obrigatório |
| --- | --- | --- |
| [`gtk/`](gtk/) | Núcleo: o próprio tema (`index.theme`, `gtk-3.0/`, `gtk-4.0/`). | Sim |
| [`gnome/`](gnome/README.md) | Tema do GNOME Shell 50.x. | Não |
| [`nix/`](nix/README.md) | Pacote e módulo do Home Manager (alternativa ao `install.sh`). | Não |
| [`steam/`](steam/README.md) | CSS para a Steam via AdwSteamGtk. | Não |
| [`kitty/`](kitty/README.md) | Paleta Prisma noturno para o terminal Kitty. | Não |
| [`hyprland/`](hyprland/README.md) | Bordas e cantos das janelas no Hyprland. | Não |

Também há `docs/` (diretrizes de design) e `licenses/`.

## Instalar o núcleo

```bash
sh install.sh             # instala
sh install.sh uninstall   # remove
```

O script:

1. copia `gtk/` para `~/.local/share/themes/Oxocarbon`;
2. acrescenta um import do CSS do GTK 4 no topo de `~/.config/gtk-4.0/gtk.css`, preservando o conteúdo existente;
3. seleciona o tema do GTK 3 e a preferência escura pelo `gsettings` (quando o dconf estiver disponível) e cria `~/.config/gtk-3.0/settings.ini` se ele não existir.

A remoção desfaz só o que o script criou e preserva edições posteriores. A preferência escura continua como está. Reabra os aplicativos para carregar o CSS.

Quem instalou com a versão 0.1.0 (scripts em Python) precisa remover a instalação antiga primeiro; o `install.sh` avisa e mostra o comando.

## No Hyprland

- **Modo escuro no libadwaita:** os apps leem a preferência pelo portal de configurações. O `xdg-desktop-portal-hyprland` não oferece essa interface; instale também o `xdg-desktop-portal-gtk`.
- **Bordas:** o módulo [`hyprland/`](hyprland/README.md) aplica a borda violeta e o raio de 12 px.

## Apps Flatpak

Depois de instalar o núcleo, libere a leitura do tema e importe o CSS do GTK 3 (o GTK 4 já recebe o import pelo `install.sh`):

```bash
flatpak override --user \
  --filesystem=xdg-config/gtk-3.0:ro \
  --filesystem=xdg-config/gtk-4.0:ro \
  --filesystem=xdg-data/themes/Oxocarbon:ro
printf '@import url("file://%s/.local/share/themes/Oxocarbon/gtk-3.0/gtk.css");\n' \
  "$HOME" >> ~/.config/gtk-3.0/gtk.css
```

Para desfazer, apague essa linha de `~/.config/gtk-3.0/gtk.css` e as três entradas de `~/.local/share/flatpak/overrides/global`. Não use `flatpak override --user --reset`, que apaga também outras permissões globais.

## Design

O fundo compartilhado usa `#161616`; cabeçalhos e menus usam `#262626`; cartões e seleções neutras usam `#393939`. A maioria dos cantos tem raio de 12 px. Os controles usam o destaque violeta da paleta; cores semânticas e imagens dos aplicativos preservam seu significado. Detalhes nas [diretrizes em inglês](docs/guidelines.md). Instruções para agentes: [docs/agents.md](docs/agents.md).

O nome público é **Quiet Theme**; o identificador interno `Oxocarbon` continua por compatibilidade com instalações anteriores.

## Licenças

[MIT](licenses/MIT) para o código original, [LGPL-2.1](licenses/LGPL-2.1) para os estilos derivados e [aviso do GNOME Shell](licenses/GNOME-Shell-COPYING) para o CSS gerado pelo módulo GNOME.
