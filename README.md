# Quiet Theme

*A quiet, dark GNOME theme.*

A referência atual de design está em [guidelines.md](docs/guidelines.md), com uma versão [HTML](docs/guidelines.html) para leitura.

Tema escuro com superfícies `#161616`, `#262626` e `#393939`, com paleta inicial inspirada no Oxocarbon Dark do Ptyxis. Primeira versão: **0.1.0**, direcionada ao **GNOME Shell 50.x**. Gerado neste ambiente com Shell **50.6**, GTK **4.22** e libadwaita **1.9**.

![Prévia real do Quiet Theme em GTK 4/libadwaita](assets/approved-gtk4.png)

A imagem acima é uma captura real da janela de demonstração GTK 4/libadwaita. Os arquivos instaláveis estão em `build/Oxocarbon`; a sessão GNOME em janela já foi iniciada com o tema; a revisão visual completa ainda está pendente.

## Nome e compatibilidade

O nome do projeto é **Quiet Theme**. A paleta inicial veio do Oxocarbon Dark do Ptyxis. Os identificadores internos `Oxocarbon` e os caminhos `oxocarbon` continuam nesta primeira versão para manter compatibilidade com instalações existentes; não representam o nome público do projeto.

## Hierarquia atual de superfícies

O fundo principal dos aplicativos agora prioriza `#161616`, tanto nas janelas quanto nas áreas de conteúdo e barras laterais. Cabeçalhos ativos, menus e diálogos usam `#262626`; cartões e controles elevados mantêm `#393939`. Cabeçalhos sem foco voltam a `#161616`. Essa decisão refina a proposta inicial para aproximar aplicativos como Bazaar, Pods e Nautilus.

## O que está implementado

- **Shell:** tema completo derivado do recurso instalado do GNOME, com superfícies neutras, painel escuro e estados de foco preservados. Configurações rápidas ativas usam ícones de destaque sobre fundo neutro; o contorno fica reservado ao foco de teclado. As referências `-st-accent-color` acompanham o GNOME.
- **GTK 3:** camada sobre Adwaita escuro para janelas, cabeçalhos, menus e áreas de conteúdo. Seleção e controles usam as cores do tema-base; o GTK 3 não oferece aqui a mesma integração dinâmica de accent color do libadwaita.
- **GTK 4/libadwaita:** variáveis de superfície, sem redefinir accent colors ou cores semânticas. A aplicação global é opcional; aplicativos podem sobrescrever as variáveis, e aplicativos GTK 4 sem libadwaita não têm cobertura garantida.
- **Instalador reversível:** preserva tema anterior, CSS de usuário e configurações alteradas pelo instalador. Alterações posteriores do usuário são conservadas.

O perfil usa os ícones Adwaita integralmente e amplia a capa do cartão de mídia nativo. Uma cápsula musical independente não faz parte desta versão. O Ptyxis deve usar sua paleta integrada **Oxocarbon Dark**, sem alterar as cores ANSI.

## Gerar e verificar

Execute no host ou num ambiente que tenha os mesmos recursos da versão do GNOME que será tematizada:

```bash
python3 scripts/build.py
python3 scripts/validate.py
```

Dependências: Python 3 com PyGObject, introspecção GTK 3/GTK 4, `gnome-shell` e `/usr/share/gnome-shell/gnome-shell-theme.gresource`. O build recusa versões fora de 50.x. Não precisa de Sass, npm ou downloads. A geração usa o CSS escuro local e preserva seletores, dimensões, cores semânticas e expressões dinâmicas do Shell.

Os testes verificam parsing GTK, referências de accent color e ciclos reais de instalação/desinstalação em diretórios temporários. Sem display, GTK 3 emite avisos de ícones durante o carregamento de Adwaita; isso não equivale a um teste visual. A revisão visual em diferentes aplicativos continua necessária.

## Instalar

Instalação local de arquivos, sem mudar preferências:

```bash
python3 scripts/install.py install
```

Para aplicar Shell e GTK 3 e ativar superfícies do libadwaita:

1. Instale e habilite a extensão GNOME **User Themes**.
2. Execute:

```bash
python3 scripts/install.py install --gtk4 --apply
```

Se já instalou, desinstale antes de executar novamente com outras opções. `--apply` verifica a extensão e guarda as preferências anteriores antes de alterá-las. Não troca a accent color escolhida, o wallpaper, a paleta do terminal ou o conjunto de ícones.

Reabra os aplicativos para carregar as mudanças GTK. Se o Shell não atualizar, encerre e entre novamente na sessão Wayland. Selecione Azul ou outra cor em **Configurações → Aparência**. No Ptyxis, escolha **Oxocarbon Dark** nas preferências do perfil.

`--gtk4` acrescenta um import gerenciado no início de `~/.config/gtk-4.0/gtk.css`, preservando o conteúdo existente. Ele afeta também aplicativos claros: use-o em conjunto com a preferência escura. Para aplicativos Flatpak, habilite o compartilhamento opcional descrito abaixo; a instalação padrão não altera permissões Flatpak.

Para testar o instalador sem escrever na sua configuração:

```bash
python3 scripts/install.py install --gtk4 --data-dir /tmp/oxocarbon-data --config-dir /tmp/oxocarbon-config
python3 scripts/install.py uninstall --data-dir /tmp/oxocarbon-data --config-dir /tmp/oxocarbon-config
```

## Desinstalar

```bash
python3 scripts/install.py uninstall
```

Restaura o tema previamente existente e o CSS original se não foram editados depois. Se houve edição no CSS, remove apenas o import gerenciado e conserva as edições. Preferências alteradas posteriormente são mantidas. O registro e os valores anteriores ficam em `~/.local/share/oxocarbon/install.json` enquanto instalado. Não mova a instalação antes de removê-la.

## Prévia com widgets reais

Numa sessão gráfica funcional:

```bash
python3 scripts/preview.py
python3 scripts/preview.py --output assets/gtk4-blue.png
python3 scripts/preview.py --accent purple --output assets/gtk4-purple.png
```

A variante roxa é uma simulação local usada apenas nessa janela para validar contraste; o tema distribuído não fixa accent colors. A janela contém controles ativos, inativos, desabilitados, foco, slider e cartões. Não é uma prévia do Shell.

Para usar um display Broadway isolado quando disponível:

```bash
GDK_BACKEND=broadway gtk4-broadwayd :5
# Em outro terminal:
GDK_BACKEND=broadway BROADWAY_DISPLAY=:5 python3 scripts/preview.py --output assets/gtk4-blue.png
```

## Arquivos e fontes

`src/` contém os overrides; `scripts/build.py` gera o tema completo. `build/manifest.json` registra a base usada.

As variáveis de superfície seguem a [documentação do libadwaita](https://gnome.pages.gitlab.gnome.org/libadwaita/doc/main/css-variables.html); a fonte da paleta está na especificação fornecida. Código original sob [MIT](licenses/MIT). O CSS derivado do GNOME Shell conserva LGPL-2.1, seus créditos e a cópia da licença em `licenses/`. Recursos SVG continuam sendo carregados do GNOME Shell instalado. O pacote contém os fontes dos overrides e gerador para reproduzir as modificações.

## Abrir o tema no GNOME em janela

No terminal normal do desktop, a partir da pasta deste projeto:

```bash
toolbox run --container Code python3 scripts/nested.py
```

Se as dependências já estiverem no host, use `python3 scripts/nested.py`. São necessários GNOME Shell 50, Mutter Devkit e `dbus-run-session`. O comando segue o [fluxo de sessão aninhada documentado pelo GNOME](https://github.com/GNOME/gnome-shell/blob/main/docs/building-and-running.md#running-a-nested-instance).

O lançador cria uma sessão D-Bus própria e um perfil em `.preview-session/`, com configuração, cache e dados separados. Uma extensão local carrega o CSS completo do Quiet Theme, sem depender de User Themes. GTK 3, superfícies GTK 4, e modo escuro ficam configurados nessa sessão. As preferências do desktop principal não são alteradas.

O log fica em `.preview-session/nested.log`. Para sair, use `Alt+F2`, digite `debugexit` e pressione Enter dentro da sessão aninhada. A preparação do perfil e a inicialização na toolbox Code foram verificadas, com a extensão ativa e sem erro. Execute fora de um sandbox que bloqueie os sockets do display e do D-Bus.

## Compartilhar o tema com aplicativos Flatpak GTK

Depois de instalar o Quiet Theme:

```bash
python3 scripts/install.py flatpak-enable
```

Configura uma regra global de usuário para Flatpaks atuais e futuros, com leitura de `xdg-config/gtk-3.0`, `xdg-config/gtk-4.0` e da pasta instalada do Quiet Theme. Também adiciona imports GTK ausentes preservando o CSS existente. Essa regra de acesso vale para todos os Flatpaks; a aparência GTK é usada pelos aplicativos compatíveis. Não força `GTK_THEME` nem troca o toolkit de aplicativos Qt/Electron.

Feche completamente e reabra os aplicativos para carregar os novos mounts e o CSS. Aplicativos com estilo próprio e runtimes com outras versões podem ter diferenças. Conteúdo da loja, capas e ícones não são recoloridos.

Para desfazer apenas o compartilhamento:

```bash
python3 scripts/install.py flatpak-disable
```

O registro fica em `~/.local/share/oxocarbon/flatpak.json`. Overrides anteriores são restaurados, e mudanças posteriores em permissões não relacionadas ou CSS são preservadas. A desinstalação completa também remove o compartilhamento gerenciado.

O funcionamento de temas e permissões é descrito na [documentação do Flatpak](https://docs.flatpak.org/en/latest/desktop-integration.html#theming). O projeto usa acesso limitado para leitura como integração local; não é uma extensão de tema publicada no Flathub.

## Perfil escolhido no formulário

As respostas originais estão em [preferences/approved.json](preferences/approved.json). As regras atuais e os limites de aplicação estão em [docs/guidelines.md](docs/guidelines.md).

```bash
python3 scripts/build.py
python3 scripts/install.py apply-preferences
```

O perfil preserva a barra superior e configura Rounded Window Corners somente se já estiver ativo, seleciona os ícones Adwaita e aplica o CSS aprovado. Guarda os valores anteriores e não muda a accent color, as fontes ou o wallpaper. Não instala extensões nem remove ações dos aplicativos.

Para desfazer apenas esse perfil:

```bash
python3 scripts/install.py restore-preferences
```

A desinstalação completa inclui essa restauração. Os aplicativos devem ser reabertos para carregar os estilos e ícones atualizados.

O guia 1.1 centraliza em **12 px** os raios que eram de 16 px, mantendo as demais medidas. `docs/guidelines.md` é textual para os agentes; o HTML inclui oito figuras com esquemas identificados e capturas reais de GTK. Para regenerar o HTML, consulte a seção de manutenção do próprio guia.

## Steam / AdwSteamGtk

A integração opcional usa o Custom CSS do AdwSteamGtk 0.9.0 já instalado:

```bash
python3 scripts/steam.py enable
# Depois de editar src/steam.css:
python3 scripts/steam.py refresh
# Para restaurar o CSS e a opção anteriores:
python3 scripts/steam.py disable
```

O helper preserva as demais opções do AdwSteamGtk e usa seu instalador oficial. O estado anterior fica em `~/.local/share/oxocarbon/steam.json`; o bloco é armazenado no `custom.css` próprio do aplicativo e volta a ser incluído em suas instalações/atualizações. Essa integração é independente da instalação GTK e deve ser removida pelo comando específico acima.

Reinicie a Steam quando conveniente para carregar a aparência. A opção de accent color automática é preservada; mudar a cor do GNOME exige reaplicar o tema da Steam. Loja/comunidade/perfis web não têm a mesma cobertura da biblioteca e chat. Veja a [documentação do tema base](https://github.com/tkashkin/Adwaita-for-Steam) e do [Custom CSS](https://github.com/Foldex/AdwSteamGtk/wiki/Custom-CSS).

## Organização

- `docs/agents.md` → `docs/guidelines.md` → `docs/guidelines.html`: instruções, regras e guia ilustrado.
- `src/`: estilos editáveis; `build/`: tema gerado.
- `scripts/`: build, instalação, integrações, validação e manutenção das imagens e do HTML.
- `assets/`: ilustrações e capturas do guia.
- `preferences/`: respostas originais usadas pelo perfil reversível.
- `licenses/`: licença do projeto e avisos das bases utilizadas.
