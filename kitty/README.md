# Módulo Kitty

Opcional. A paleta **Prisma noturno** do tema aplicada ao terminal [Kitty](https://sw.kovidgoyal.net/kitty/conf/), sobre as mesmas superfícies do tema: fundo `#161616`, texto `#F4F4F4` e acentos violeta `#AB65FF`, turquesa `#00E0B8` e rosa `#FF4FA3`.

`quiet-prisma.conf` define texto, fundo, cursor, seleção, links, bordas, abas, marcações e as 16 cores ANSI. As cores 16–255 seguem a tabela padrão do Kitty.

## Ativar

```bash
cp kitty/quiet-prisma.conf ~/.config/kitty/
echo 'include quiet-prisma.conf' >> ~/.config/kitty/kitty.conf
```

Se o `kitty.conf` já incluir outro tema, apague a linha dele para as cores não se sobreporem. Recarregue com `Ctrl+Shift+F5`.

## Remover

Apague a linha `include quiet-prisma.conf` do `kitty.conf` e o arquivo `~/.config/kitty/quiet-prisma.conf`.

## Cores

| Uso | Cor |
| --- | --- |
| Fundo | `#161616` |
| Texto | `#F4F4F4` |
| Cursor, aba ativa, borda ativa | `#AB65FF` |
| Seleção e links | `#00E0B8` |
| Marcação 3 | `#FF4FA3` |
| Aba inativa | `#262626` / `#B8BDC2` |
| Borda inativa | `#393939` |
| Aviso (bell) | `#FFC247` |

| ANSI | Normal | Clara |
| --- | --- | --- |
| Preto | `#707070` | `#9C9C9C` |
| Vermelho | `#FF5F88` | `#FF8AA9` |
| Verde | `#00D9A8` | `#73EFCB` |
| Amarelo | `#F7C867` | `#FFE29B` |
| Azul | `#8E8BFF` | `#B5B1FF` |
| Magenta | `#AB65FF` | `#CB9BFF` |
| Ciano | `#35DAE6` | `#86EEF1` |
| Branco | `#D7DCE0` | `#F4F4F4` |
