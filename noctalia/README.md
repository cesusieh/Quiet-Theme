# Módulo Noctalia

Opcional. Paleta Quiet para o [Noctalia](https://docs.noctalia.dev/noctalia/theming/palette/) 5.x, com as superfícies do tema, destaques neutros e as cores de terminal da paleta **Frio luminoso** (seção 2.5 das [diretrizes](../docs/guidelines.md)). Verificado com Noctalia 5.8.0 no Umbriel 1.1.0.

- `Quiet.json`: a paleta, só com a variante escura. O Noctalia usa a mesma nos dois modos.
- `quiet.toml`: pinta de roxo só o workspace em foco na barra.

## Ativar

```bash
mkdir -p ~/.config/noctalia/palettes
cp noctalia/Quiet.json ~/.config/noctalia/palettes/Quiet.json
cp noctalia/quiet.toml ~/.config/noctalia/quiet.toml
noctalia msg color-scheme-set custom Quiet
```

## Cores

| Papel | Valor | Uso |
| --- | --- | --- |
| `surface` / `surface_container` | `#161616` / `#262626` | Fundo e painéis. |
| `primary` | `#DDE1E6` | Botões, chaves, abas e itens ativos. |
| `secondary` | `#B8BDC2` | Workspaces sem foco e destaques de apoio. |
| `tertiary` | `#B084FF` | Workspace em foco e marca de encaixe de janelas. |
| `error` | `#FF5F88` | Erros. |

O roxo fica restrito a detalhes pequenos; botões e painéis permanecem neutros.

## Bordas no Umbriel

O modelo do Umbriel usa `primary` na borda em foco e `#262626` nas demais. Para seguir as diretrizes, fixe as cores em `~/.config/umbriel/config.toml`:

```toml
[appearance]
corner_radius = 12

[colors.border]
focused = "#b084ffFF"
unfocused = "#393939FF"
```

## Apps GTK

Os modelos `gtk3` e `gtk4` do Noctalia escrevem as próprias cores em `~/.config/gtk-3.0` e `~/.config/gtk-4.0`. Para usar o núcleo Quiet nesses apps, desative os dois modelos antes de rodar o `install.sh`.

## Remover

```bash
noctalia msg color-scheme-set builtin Noctalia
rm ~/.config/noctalia/palettes/Quiet.json ~/.config/noctalia/quiet.toml
```
