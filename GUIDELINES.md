# Quiet Theme para GNOME — guia de design

**Versão do guia:** 1.1 · **Atualizado:** 31 de outubro de 2026 · **Estado:** direção aprovada

Um desktop escuro, simples e legível. O conteúdo ocupa o primeiro plano; o tema organiza as superfícies e torna as interações claras.

Este guia registra as decisões do projeto. Ele não é uma promessa de controle sobre a aparência ou o comportamento de todos os aplicativos.

## 1. Direção visual

O Quiet Theme usa o fundo `#161616` como base comum dos aplicativos. Menus, cabeçalhos e cartões ganham presença por contraste de superfície e espaçamento. O visual é plano, com cantos suaves, sem divisores decorativos ou sombras de elevação.

A cor de destaque acompanha o GNOME. Ela identifica foco, ação principal, controles ativos e progresso. Não preenche grandes áreas de decoração.

As escolhas aprovadas são:

- Densidade confortável e tipografia do sistema.
- Superfícies sólidas, sem vidro ou blur.
- Cantos suaves e aparência plana.
- Seleção neutra, com foco de teclado visível.
- Barra superior com aparência padrão do GNOME e ícones Adwaita.
- Notificações visualmente discretas, OSD pequeno e capa musical maior.
- Transições suaves de referência em **220 ms**.
- Accent color e wallpaper existentes preservados.

As respostas originais ficam em [preferences/approved.json](preferences/approved.json). A decisão posterior de usar accent color direta no volume também faz parte deste guia.

### Uso deste documento por agentes

Este Markdown é a referência textual para implementação. Não contém imagens; os exemplos visuais ficam no HTML de leitura.

- Priorizar as decisões atuais deste guia quando elas substituírem respostas históricas do formulário.
- Alterar apenas a propriedade solicitada: raio não é padding, tamanho de ícone ou duração de animação.
- Preservar foco, ações, contraste, acessibilidade e preferências que não fazem parte da mudança.
- Conferir a alteração nos arquivos fonte, no tema gerado e na instalação ativa quando aplicável.
- Distinguir implementação real, esquema ilustrativo e recurso ainda dependente do aplicativo.

## 2. Paleta e superfícies

### 2.1 Tokens do tema

| Token | Valor | Uso |
| --- | --- | --- |
| `canvas` | `#161616` | Fundo de janelas, conteúdo e barras laterais. |
| `surface` | `#262626` | Cabeçalhos ativos, menus, popovers, diálogos e notificações. |
| `surface-raised` | `#393939` | Cartões, controles elevados e seleção neutra. |
| `surface-hover` | `#484848` | Hover de controles que precisam de uma camada adicional. |
| `text-primary` | `#FFFFFF` | Conteúdo principal, títulos e ações. |
| `text-secondary` | `#DDE1E6` | Descrições, informações complementares e ícones secundários. |
| `text-disabled` | `#6F6F6F` | Referência para elementos indisponíveis; não usar como texto essencial ativo. |
| `accent` | Dinâmico | Cor escolhida em Aparência no GNOME. |
| `semantic` | Nativo do aplicativo | Erro, aviso, sucesso e outras informações semânticas. |

Os tokens expressam papéis. As aplicações podem usar opacidade e cores derivadas nativas para estados específicos; elas não precisam exibir todos os tons da tabela ao mesmo tempo.

### 2.2 Hierarquia

| Camada | Superfície | Resultado esperado |
| --- | --- | --- |
| Área principal | `canvas` | Bazaar, Pods e Nautilus compartilham uma base escura. |
| Navegação lateral | `canvas` | A navegação se integra à janela, sem uma faixa clara obrigatória. |
| Cabeçalho ativo | `surface` | A área de ações aparece sem dominar o conteúdo. |
| Cabeçalho sem foco | `canvas` | A janela perde destaque sem perder legibilidade. |
| Menu ou diálogo | `surface` | Uma superfície separada e sólida, sem sombra. |
| Cartão ou controle | `surface-raised` | O agrupamento fica claro pelo preenchimento. |

**Aplicar:** usar `#161616` no fundo geral e `#393939` nos cartões.

**Evitar:** mudar a janela inteira para `#393939` ou usar um cinza diferente em cada aplicativo apenas por decoração.

### 2.3 Accent color: preenchimento e detalhes

O libadwaita distingue a cor de fundo de destaque, sua cor de texto e uma versão própria para detalhes sobre superfícies neutras. Usar os pares fornecidos pelo sistema mantém essa relação. [Referência do libadwaita](https://gnome.pages.gitlab.gnome.org/libadwaita/doc/main/css-variables.html).

| Situação | Regra do Quiet Theme |
| --- | --- |
| Botão de ação principal | Fundo de accent color e foreground correspondente. |
| Switch ativo | Controle nativo, seguindo a accent color. |
| Foco de teclado | Contorno nativo ou equivalente claramente visível. |
| Ícone ativo sobre fundo neutro | Pode usar a cor derivada nativa para manter a leitura. |
| Barra de volume do OSD | **Accent color direta**, sem mistura com branco. |
| Seleção de linhas e arquivos | Fundo neutro `#393939`; foco continua separado e visível. |

No Shell, a barra do volume usa:

```css
.osd-window .level {
  -barlevel-active-background-color: -st-accent-color;
}
```

Em componentes GTK 4/libadwaita próprios, uma ação principal usa:

```css
button.suggested-action {
  background-color: var(--accent-bg-color);
  color: var(--accent-fg-color);
}
```

Não fixar azul, ciano ou outra cor nos controles para simular a accent color. O azul ANSI do terminal, `#33B1FF`, não substitui a preferência do GNOME. O tom clareado usado pelo sistema em texto ou foco não deve ser confundido com uma segunda cor decorativa.

### 2.4 Cores semânticas e conteúdo

Preservar os significados dos aplicativos. Um erro pode continuar vermelho, e um aviso pode continuar amarelo. Não transformar todos os estados em azul ou cinza.

Capas, fotos, banners, logotipos e ícones de aplicativos são conteúdo. Um banner roxo no Bazaar não indica que o tema deixou de carregar.

A paleta ANSI do Ptyxis permanece independente da accent color. Usar a paleta integrada **Oxocarbon Dark**, sem recolorir os programas do terminal pelo CSS do desktop.

## 3. Geometria e espaçamento

### 3.1 Cantos

Usar uma família de raios, adaptada ao tamanho e à função do componente.

| Componente | Referência atual |
| --- | --- |
| Janelas GTK e cantos da extensão de janelas | 12 px. |
| Menus principais do Shell e configurações rápidas | 24 px. |
| Popovers GTK | 12 px. |
| Cartões, notificações, diálogos do Shell e OSD | 12 px. |
| Campos de entrada | 12 px. |
| Capas no cartão musical | 12 px. |
| Switches, botões circulares e controles divididos | Preservar a geometria funcional nativa. |

**Token base de curvatura: `radius-base = 12 px`.** Todo componente do projeto que usava raio de 16 px passa a usar 12 px. Os menus do Shell continuam com 24 px; círculos, cápsulas e encaixes nativos permanecem específicos. Não alterar paddings, dimensões de ícones ou tamanhos de fonte de 16 px por causa desta regra.

Os valores são pixels lógicos de referência, não pixels físicos da tela. Janelas maximizadas ou lado a lado mantêm as adaptações nativas do gerenciador de janelas.

Não aplicar um único `border-radius` global a todos os widgets. Nos controles divididos, preservar o encaixe entre o botão e a seta.

### 3.2 Espaçamento

A densidade aprovada é confortável. Usar **4, 8, 12, 16 e 24 px** como escala de referência para novos componentes, sem reescrever indiscriminadamente o espaçamento dos widgets existentes.

- 4–8 px para relações próximas, como texto e descrição.
- 8–12 px entre controles relacionados.
- 16–24 px para margens de cartões e separação de grupos.

Se um rótulo importante estiver cortado, ajustar a largura ou a disposição antes de reduzir a fonte. Validar com os textos em português e com texto ampliado.

### 3.3 Bordas e sombras

O perfil aprovado é plano. Separar áreas por preenchimento, espaçamento e posição.

Remover linhas decorativas entre notificações e calendário, grupos de navegação e itens de menu. Preservar áreas de redimensionamento, foco, estados de erro e outros indicadores necessários à interação.

**Aplicar:** um cartão sólido sobre o canvas, com espaço ao redor.

**Evitar:** sombra forte, contorno colorido permanente ou uma linha usada apenas para preencher espaço vazio.

## 4. Tipografia e ícones

### 4.1 Tipografia

Usar a fonte e a escala definidas pelo sistema. Não impor uma família específica aos aplicativos.

Diferenciar título, corpo e legenda por hierarquia nativa e peso. Evitar caixa alta em conteúdo longo, fontes pequenas para informações importantes e excesso de texto em negrito.

Não diminuir o texto de uma descrição importante para fazer um layout caber. A referência de implementação precisa funcionar com ampliação de texto.

### 4.2 Ícones

Usar o conjunto **Adwaita completo**, incluindo pastas, ícones comuns e simbólicos. Não instalar substituições de pastas pelo projeto. A decisão substitui a opção de pastas cinza marcada originalmente no formulário.

Preservar os significados dos pictogramas. Ícones de status podem seguir a accent color quando ativos; cores semânticas continuam disponíveis. Não recolorir logotipos ou capas como se fossem decoração do sistema.

O conjunto de ícones é um recurso separado do CSS. Alterar a pasta do Nautilus por CSS global não substitui um tema de ícones.

### 4.3 Símbolo da marca

O símbolo do Quiet Theme é uma moldura de cantos suaves em forma de losango simétrico, com o quadrado girado exatamente 45°. Os vértices ficam alinhados aos eixos horizontal e vertical. Usar a mesma proporção nos documentos: 24 × 24 px, traço de 4 px e raio de 5 px. Centralizar verticalmente o símbolo e o nome no cabeçalho. Essa geometria de marca não é um token de raio dos controles.

## 5. Componentes

### 5.1 Painel

A barra superior mantém a aparência padrão do GNOME: usar o estilo nativo de base, sem cor, arredondamento, sombra ou margens adicionais do Quiet Theme. Não aplicar o token de raio de 12 px à barra.

Não configurar novamente o modo flutuante pelo perfil. As configurações de aparência do Dash to Panel alteradas pelo projeto foram removidas. Preservar a extensão, a posição, os itens e as funções que o usuário utiliza.

### 5.2 Configurações rápidas

Menu em `surface`, controles em `surface-raised`. Alternâncias ativas mantêm fundo neutro e identificação por ícone de destaque. Os controles divididos precisam parecer uma única peça.

O contorno de foco aparece na navegação por teclado. Não desenhar uma borda inferior apenas na metade esquerda do controle: ela cria um contorno em “L”.

### 5.3 Listas, arquivos e seleção

Área de conteúdo e barra lateral usam `canvas`. A seleção usa `surface-raised`; hover pode usar um cinza de interação adequado ao contexto.

Seleção e foco são estados diferentes. Um item selecionado precisa continuar reconhecível quando a janela perde foco, e a navegação de teclado precisa continuar visível. A seleção de texto preserva o comportamento nativo.

### 5.4 Botões e campos

Ações principais são preenchidas com accent color. Ações secundárias usam superfícies neutras; ações destrutivas preservam sua semântica.

Campos ficam discretos em repouso e claros quando recebem foco. Mensagens de erro devem explicar o problema; não depender apenas da mudança de cor.

Estados desabilitados têm menor presença, mas não devem parecer ações disponíveis.

### 5.5 Notificações

Usar cartões sólidos, planos e com hierarquia clara entre origem, título e mensagem. A aparência é silenciosa: pouca decoração e nenhuma sombra de elevação.

“Silenciosa” descreve o tratamento visual. Não ativar Não Perturbe, bloquear sons ou esconder ações dos aplicativos como consequência de uma mudança de tema.

### 5.6 Música

Usar o cartão MPRIS nativo, com capa de **68 px** quando o player fornecer a imagem. A capa é conteúdo e pode ser colorida.

Se não houver capa, usar o ícone de fallback. Não fabricar uma capa nem duplicar controles do player. Uma cápsula musical independente exigiria uma decisão e uma implementação separadas.

### 5.7 Volume e brilho

O OSD é pequeno, sólido e plano, com raio de 12 px. Referências atuais: ícone de **18 px**, padding de **12 × 16 px**, trilha de **4 px** e largura mínima da trilha de **130 px**.

O preenchimento de volume usa a accent color direta. Preservar o estado semântico de sobre-amplificação do controle nativo. Não mudar o comportamento do volume para ajustar apenas a aparência.

### 5.8 Progresso

Preferir trilha contínua e fina, com a accent color indicando avanço. O GTK usa uma referência de 4 px de altura.

A lógica pertence ao aplicativo: não converter atividade indeterminada em uma porcentagem inventada nem ocultar uma tarefa em andamento.

### 5.9 Estados vazios

A direção aprovada é contemplativa: ícone discreto, mensagem curta e pouco ruído.

Essa regra orienta componentes próprios ou alterações específicas por aplicativo. O tema global não deve esconder botões de criar, conectar ou recuperar dados para fazer o estado vazio parecer mais limpo.

### 5.10 Menus de contexto

Menus de contexto, como o do Ptyxis, seguem a regra de agrupamento por espaço. Remover o desenho das linhas de seção, seja ele produzido por um widget `separator` ou por bordas das linhas de uma lista. Preservar atalhos, itens desabilitados, hover, foco e ações disponíveis.

O CSS GTK já carregado por um aplicativo pode permanecer em memória. Validar uma mudança em uma instância nova; não encerrar terminais ou processos do usuário apenas para atualizar a aparência.

### 5.11 ArcMenu

O ArcMenu herda o tema do Shell, com o tema próprio da extensão desativado. Neste componente, usar fundo `#161616`, busca `#262626` e busca em hover/foco `#303030`. A seleção usa `#393939`. Menu, busca e itens têm cantos de 12 px, sem borda ou sombra. Indicar foco por mudança de superfície, sem apagar a identificação do item ativo.

A fonte do ArcMenu é uma exceção local aprovada: **16 px** no menu e no campo de busca. Não aplicar esse tamanho aos demais componentes ou aplicativos.

### 5.12 Steam com AdwSteamGtk

A Steam usa a integração CSS específica em `src/steam.css`, aplicada pelo AdwSteamGtk sobre o Adwaita for Steam. O CSS GTK do desktop não substitui essa integração.

Usar canvas `#161616`, cabeçalhos e menus `#262626`, cartões `#393939` e cantos de 12 px. Remover sombras e contornos decorativos pelos tokens do tema base; preservar foco, cores semânticas, capas e conteúdo dos jogos.

Manter as opções existentes do AdwSteamGtk. A configuração de accent color automática é resolvida pelo instalador: após mudar a accent color do GNOME, reaplicar a integração para atualizar a Steam. Não prometer sincronização ao vivo.

A integração foi verificada com AdwSteamGtk 0.9.0 e as variáveis da instalação local. Biblioteca, chat e overlay são o escopo do mecanismo de temas; páginas web da loja, comunidade e perfis têm limitações próprias. [Referência do Adwaita for Steam](https://github.com/tkashkin/Adwaita-for-Steam).

O instalador guarda o CSS anterior e permite atualização/restauração por `scripts/steam.py`. Reiniciar a Steam fica a cargo do usuário; não encerrar jogos ou sessões automaticamente para aplicar CSS.

## 6. Movimento

Usar **220 ms** como referência para transições suaves de controles. Preferir mudanças discretas de preenchimento e estado; evitar movimento decorativo constante.

Respeitar as preferências de acessibilidade. O GTK 4 do tema restringe essas transições à condição de movimento não reduzido. Animações comandadas pelo aplicativo ou pelo Shell continuam sob controle desses componentes.

Não alterar globalmente a preferência de animações do usuário ao aplicar o tema.

## 7. Legibilidade e acessibilidade

Adotar **4,5:1** como referência mínima para texto normal importante e **3:1** para texto grande, observadas as definições de tamanho e peso da WCAG. Elementos inativos têm tratamento específico; isso não autoriza usar texto apagado em conteúdo ativo. [Referência de contraste da W3C](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html).

As combinações opacas da nossa paleta têm estas relações aproximadas de contraste:

| Fundo | Texto `#FFFFFF` | Texto `#DDE1E6` |
| --- | --- | --- |
| `#161616` | 18,10:1 | 13,78:1 |
| `#262626` | 15,13:1 | 11,52:1 |
| `#393939` | 11,55:1 | 8,79:1 |

Esses valores não validam automaticamente componentes com transparência, overlays, imagens ou cores derivadas. Verificar a combinação final renderizada.

Testar teclado, texto ampliado, alto contraste e nomes acessíveis, conforme as [orientações de acessibilidade do GNOME](https://developer.gnome.org/hig/guidelines/accessibility.html). O tema não deve remover indicadores funcionais para atender a uma preferência estética.

## 8. Escopo de implementação

| Camada | O que o projeto controla | Limite |
| --- | --- | --- |
| GNOME Shell | CSS de painel, menus, notificações e OSD. | Layouts e comportamentos podem depender do Shell ou de extensões. |
| GTK 3 | Camada visual sobre Adwaita escuro. | Não oferece a mesma integração dinâmica de accent color do libadwaita. |
| GTK 4/libadwaita | Tokens de superfície e ajustes de componentes. | Aplicativos podem sobrescrever estilos ou usar widgets próprios. |
| Flatpak GTK | Acesso de leitura ao CSS e ao tema instalado. | Aplicativos precisam ser reabertos; runtimes e estilos próprios podem variar. |
| Ícones | Seleção do conjunto Adwaita existente. | Sem conjunto próprio de pastas; conteúdo e ícones de aplicativos permanecem independentes. |
| Extensões existentes | Cantos e sombras compatíveis; barra superior preservada. | Não voltar a personalizar o painel ou instalar outra extensão para simular um desenho do HTML. |

O artefato HTML é um laboratório de propostas e um formulário de escolhas. Não é uma captura do GNOME nem prova de que cada comportamento desenhado já foi implementado.

## 9. Referências do projeto

| Arquivo | Papel |
| --- | --- |
| [GUIDELINES.md](GUIDELINES.md) | Regras de design atuais. |
| [preferences/approved.json](preferences/approved.json) | Respostas originais do formulário. |
| [preferences/IMPLEMENTATION.md](preferences/IMPLEMENTATION.md) | Aplicação das respostas e limitações conhecidas. |
| [src/shell.css](src/shell.css) | Overrides do GNOME Shell. |
| [src/gtk3.css](src/gtk3.css) | Estilo GTK 3. |
| [src/gtk4.css](src/gtk4.css) | Estilo GTK 4/libadwaita. |
| [VALIDATION.md](VALIDATION.md) | Registro de verificações e testes pendentes. |
| [preview/oxocarbon-lab.html](preview/oxocarbon-lab.html) | Exploração visual e formulário. |
| [gnome-oxocarbon-ptyxis-tema.md](gnome-oxocarbon-ptyxis-tema.md) | Especificação inicial e origem da paleta. |

Quando surgir uma nova decisão visual, atualizar o guia e a implementação correspondente. Preservar as respostas originais e distinguir novas decisões de opções que apenas aparecem no laboratório.

### Regeneração dos documentos visuais

O Markdown é a fonte textual. As figuras são inseridas apenas na versão de leitura por `scripts/render-guide.py`, sem adicionar imagens a este arquivo.

```bash
python3 scripts/render-guide-figures.py
python3 scripts/preview-menu.py
python3 scripts/preview.py --output preview/approved-gtk4.png
python3 scripts/render-guide.py
```

A saída de leitura é exclusivamente HTML; não gerar ou distribuir PDF. A fonte para agentes é este único arquivo `GUIDELINES.md`.

As ferramentas de documentação usam as dependências opcionais Python Markdown e Playwright com Chromium. As capturas reais de GTK precisam de uma sessão gráfica acessível. Os esquemas em `preview/guide-figures.html` são desenhados em HTML/SVG e renderizados pelo navegador; não devem ser apresentados como capturas do desktop. Manter legendas que identifiquem o tipo de cada figura.

## 10. Revisão antes de entregar

- [ ] O fundo principal continua em `#161616`?
- [ ] As três superfícies têm papéis claros e coerentes entre os aplicativos?
- [ ] A accent color acompanha a preferência do GNOME?
- [ ] O volume usa a accent color direta, sem clareamento para ciano?
- [ ] O visual continua plano, sólido e sem divisores decorativos?
- [ ] Texto, seleção e foco continuam legíveis em todos os estados?
- [ ] Os textos em português e o texto ampliado cabem sem cortes importantes?
- [ ] Teclado, alto contraste e movimento reduzido foram considerados?
- [ ] Ações, erros, avisos e operações em andamento continuam acessíveis?
- [ ] GTK 3, GTK 4 e Flatpak foram verificados separadamente?
- [ ] Protótipos, mudanças aplicadas e limitações estão identificados corretamente?
- [ ] Instalação e restauração preservam as preferências anteriores e as edições posteriores?
