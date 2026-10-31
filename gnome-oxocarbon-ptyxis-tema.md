# GNOME Oxocarbon Dark — especificação do tema

**Versão:** 0.1 · **Data:** 30 de outubro de 2026 · **Estado:** direção visual definida; implementação pendente

## Visão

Um desktop GNOME escuro, simples e legível, baseado na paleta **Oxocarbon Dark incluída no Ptyxis**. O ambiente usa camadas de cinza quase pretas e reserva a cor de destaque para seleção, foco e controles ativos. O terminal conserva sua paleta ANSI completa para programas de linha de comando; essas cores não decoram a interface do sistema.

As imagens conceituais desta conversa mostram a direção visual. Elas não são capturas de um tema instalado nem especificam detalhes exatos de GTK, Shell ou extensões.

## 1. Paleta de origem: Ptyxis Oxocarbon Dark

Os valores abaixo são transcritos do arquivo `Oxocarbon Dark.palette` distribuído com o Ptyxis. `Color0` a `Color7` são as cores ANSI normais; `Color8` a `Color15`, as variantes brilhantes. O arquivo repete várias cores entre as duas séries.

| Propriedade | Valor | Papel |
| --- | --- | --- |
| `Background` | `#161616` | Fundo do terminal e referência para o fundo geral |
| `Foreground` | `#FFFFFF` | Texto principal do terminal |
| `Cursor` | `#6F6F6F` | Cursor do terminal |

| ANSI | Valor | ANSI brilhante | Valor |
| --- | --- | --- | --- |
| `Color0` preto | `#262626` | `Color8` cinza escuro | `#393939` |
| `Color1` vermelho | `#EE5396` | `Color9` | `#EE5396` |
| `Color2` verde | `#42BE65` | `Color10` | `#42BE65` |
| `Color3` amarelo | `#FFE97B` | `Color11` | `#FFE97B` |
| `Color4` azul | `#33B1FF` | `Color12` | `#33B1FF` |
| `Color5` magenta | `#FF7EB6` | `Color13` | `#FF7EB6` |
| `Color6` ciano | `#3DDBD9` | `Color14` | `#3DDBD9` |
| `Color7` cinza claro | `#DDE1E6` | `Color15` branco | `#FFFFFF` |

**Fonte:** [arquivo Oxocarbon Dark.palette no código-fonte empacotado do Ptyxis](https://sources.debian.org/src/ptyxis/50.1-1/src/palettes/Oxocarbon%20Dark.palette/). Esse arquivo indica que a paleta foi gerada a partir do tema Oxocarbon Dark do projeto Gogh.

## 2. Tokens propostos para o GNOME

Esta seção é **uma decisão de design para o nosso tema**, não uma transcrição de variáveis nativas do Ptyxis.

| Token | Cor | Aplicação |
| --- | --- | --- |
| `canvas` | `#161616` | Fundo-base, painel e áreas escuras |
| `surface` | `#262626` | Janelas, menus e cartões |
| `surface-raised` | `#393939` | Controles elevados, hover e separação de camadas |
| `text-primary` | `#FFFFFF` | Títulos e conteúdo principal |
| `text-secondary` | `#DDE1E6` | Descrições e informações secundárias |
| `text-disabled` | `#6F6F6F` | Elementos desabilitados; evitar em texto pequeno importante |
| `terminal-blue` | `#33B1FF` | Azul ANSI do Ptyxis; também pode orientar detalhes de wallpaper e material visual |
| `accent` | cor do sistema | Seleção, foco, botões e indicadores ativos do GNOME |

### Regra de cor

- Fora do terminal, manter o visual quase monocromático. Usar a accent color apenas onde ela informa estado ou ação.
- O modo de apresentação padrão usa **Azul** nas configurações de Aparência do GNOME. Na implementação padrão do libadwaita, o azul de fundo de controles é `#3584E4`; seu azul para texto/detalhes isolados sobre fundo escuro é `#81D0FF`. Portanto, o GNOME e o azul ANSI `#33B1FF` do Ptyxis são próximos, mas **não idênticos**.
- O tema deve continuar legível se a pessoa escolher outra accent color do GNOME. Componentes próprios do Shell e da cápsula musical devem buscar a cor do sistema em vez de fixar `#33B1FF` no CSS. Um wallpaper com linha azul pode ser uma variante opcional para quem escolheu Azul; o wallpaper-base deve ser neutro.
- Vermelho, verde, amarelo, magenta e ciano da tabela ANSI podem aparecer no **conteúdo do Ptyxis**, conforme o programa executado. Não usá-los como decoração de pastas, botões, painel ou janelas. Estados de erro e aviso dos aplicativos preservam suas cores semânticas quando necessárias.

**Referência GNOME:** [variáveis de cor e accent colors do libadwaita](https://gnome.pages.gitlab.gnome.org/libadwaita/doc/main/css-variables.html).

## 3. Componentes visuais

### Painel do GNOME

- Fundo `canvas`, com texto e ícones claros.
- Relógio e indicadores discretos; a accent color aparece em estados ativos, não como preenchimento de toda a barra.
- A cápsula de música é um componente **proposto para uma extensão**, não um recurso que a paleta do Ptyxis fornece. Usar superfície `surface`, capa em tons neutros, progresso e controles ativos seguindo a accent color do sistema. Quando não houver reprodução, ocultar ou reduzir a cápsula.

### Configurações rápidas e notificações

- Popover em `surface`, controles em `surface-raised` e hierarquia baseada em contraste e espaçamento.
- Alternância ativa e progresso seguem a accent color. Alternância inativa permanece cinza.
- Evitar grandes blocos coloridos quando um ícone, traço ou seleção comunicar o estado com clareza.

### Janelas e Arquivos

- Áreas de trabalho em `surface`; cabeçalhos e camadas elevadas podem usar `surface-raised` conforme a hierarquia.
- Seleção em Arquivos e foco de teclado seguem a accent color do sistema.
- Ícones e pastas preferencialmente neutros. Quando o conjunto de ícones permitir, uma marca azul discreta pode identificar o item ativo, sem transformar todas as pastas em azul saturado.

### Ptyxis

- Selecionar a paleta integrada **Oxocarbon Dark** no Ptyxis. Preservar `Background`, `Foreground`, `Cursor` e os 16 valores ANSI da seção 1.
- A paleta integrada consultada não declara `UseSystemAccent=true`. Assim, **não presumir** que o azul ANSI do terminal mudará junto com a accent color do GNOME. O Ptyxis oferece essa chave para paletas personalizadas, mas alterar a paleta integrada já seria uma variante própria do nosso projeto.
- O objetivo visual é alinhar as superfícies do terminal ao tema. Cores de `ls`, `git`, editores e outros programas continuam sendo definidas por cada programa ou por sua configuração de cores.

**Referência Ptyxis:** [formato das paletas e opção `UseSystemAccent`](https://manpages.opensuse.org/Tumbleweed/ptyxis/ptyxis.1.en.html).

## 4. Escopo de implementação

1. **Base:** tokens e recursos visuais do tema escuro.
2. **GNOME Shell:** painel, menus, configurações rápidas, notificações e estados de interação, respeitando a accent color escolhida.
3. **Aplicativos:** verificar GTK 3 e GTK 4/libadwaita separadamente; a aparência de aplicativos libadwaita depende das variáveis e escolhas do próprio aplicativo. Não prometer cobertura universal de programas de terceiros.
4. **Ptyxis:** usar a paleta Oxocarbon Dark incluída no aplicativo como referência e opção recomendada.
5. **Extras opcionais:** wallpaper neutro, variante azul, ícones e cápsula musical. Cada extra deve funcionar sem exigir os demais.

## 5. Critérios para validar a primeira versão

- O fundo do Ptyxis e a base visual do desktop usam `#161616`.
- Janelas e menus mostram camadas claras entre `#161616`, `#262626` e `#393939`.
- Texto principal e secundário continuam legíveis; `#6F6F6F` não carrega informações essenciais pequenas.
- Com **Azul** selecionado no GNOME, foco, seleção e controles ativos combinam visualmente com o azul ANSI `#33B1FF` do Ptyxis.
- Ao mudar a accent color no GNOME, os componentes próprios do tema acompanham a escolha sem recolorir a paleta ANSI integrada do Ptyxis.
- Nenhum rosa, roxo, verde ou ciano aparece na decoração do desktop; eles só podem surgir como cores semânticas necessárias ou no conteúdo do terminal.
- Testar painel, visão geral, Arquivos, configurações rápidas, notificações, Ptyxis e a cápsula musical nos estados ativo, inativo e com foco por teclado.

## 6. Decisões ainda abertas

- Nome final e forma de distribuição do tema.
- Conjunto de ícones e wallpaper final.
- Implementação da cápsula musical e suas ações ao clicar.
- Versões do GNOME a oferecer suporte após identificar o ambiente de instalação.

