# Quiet Theme

*Um tema GNOME escuro e tranquilo.*

Superfícies escuras e sólidas, cores de destaque nativas, espaçamento confortável e visual plano para **GNOME Shell 50.x**, GTK 3 e GTK 4/libadwaita. Versão atual: **0.1.0**. Gerado e verificado com Shell 50.6, GTK 4.22 e libadwaita 1.9.

Consulte as [diretrizes de design em inglês](docs/guidelines.md) ou o [guia ilustrado em português](docs/guidelines.html). As instruções para agentes estão em [docs/agents.md](docs/agents.md).

![Quiet Theme em uma janela com widgets reais de GTK 4/libadwaita](assets/approved-gtk4.png)

A imagem mostra um aplicativo de demonstração real. Ela não representa a cobertura completa de todos os aplicativos ou do Shell.

## Design

O fundo compartilhado usa `#161616`; cabeçalhos e menus usam `#262626`; cartões e seleções neutras usam `#393939`. A maioria dos cantos tem raio de 12 px, os menus principais do Shell mantêm 24 px e a barra superior preserva a aparência nativa do GNOME. Os ícones usam o conjunto Adwaita completo. Os controles acompanham a cor de destaque do sistema; cores semânticas e imagens dos aplicativos preservam seu significado.

A paleta inicial veio do Oxocarbon Dark do Ptyxis. O nome público é **Quiet Theme**; os identificadores `Oxocarbon` e os caminhos de instalação existentes continuam compatíveis com instalações anteriores. O Ptyxis deve usar sua paleta integrada **Oxocarbon Dark**, independentemente do CSS do desktop.

## Gerar e validar

```bash
python3 scripts/build.py
python3 scripts/validate.py
```

Requer Python 3, PyGObject, introspecção GTK 3/4, GNOME Shell e `/usr/share/gnome-shell/gnome-shell-theme.gresource`. Gere o tema com os mesmos recursos do Shell presentes no desktop de destino. O build recusa versões fora de 50.x e não precisa de Sass, npm ou downloads.

A validação verifica a sintaxe do CSS, as cores de destaque dinâmicas do Shell, as referências a recursos e ciclos reais de instalação e restauração em diretórios temporários. A revisão visual nos aplicativos continua necessária.

## Nix e Home Manager

A flake exporta o pacote GTK em `packages.x86_64-linux.gtk` (também como `default`) e o módulo opt-in em `homeModules.gtk`. O pacote contém somente os recursos de GTK 3/4 e suas licenças; não instala GNOME Shell, Flatpak, portais, cursor, fontes ou configurações do compositor.

```nix
inputs.quiet-theme = {
  url = "git+ssh://git@github.com/cesusieh/quiet-theme.git";
  inputs.nixpkgs.follows = "nixpkgs";
};
```

Importe o módulo na configuração do usuário do Home Manager:

```nix
{
  imports = [ inputs.quiet-theme.homeModules.gtk ];

  quiet.gtk.enable = true;
  # quiet.gtk.package = inputs.quiet-theme.packages.${pkgs.system}.gtk;
  # quiet.gtk.preferDark = true;
}
```

O módulo usa o `pkgs` do consumidor, seleciona `Oxocarbon` apenas para GTK 3, compõe o CSS do GTK 4 antes das regras adicionais do usuário e solicita a aparência escura pelo dconf. `gtk.gtk3.enable = false` e `gtk.gtk4.enable = false` continuam sendo respeitados. O roteamento dos portais permanece responsabilidade do sistema consumidor. A personalização global de libadwaita é um mecanismo não oficial e alguns aplicativos podem ignorar ou conflitar com o CSS.

O primeiro sistema publicado e verificado é `x86_64-linux`. O teste do módulo usa Home Manager `6eb2d33d1d0c95a37ef6443c88e6c1686012ee8b`, Nixpkgs `ac588ef1c914865dad517b337ea0eb9694a4021c` e `home.stateVersion = "25.05"`. O acesso ao repositório privado deve ser configurado pelo Git/SSH do consumidor; não inclua credenciais na URL nem caminhos locais no lockfile.

```bash
nix build .#gtk --no-link
nix flake check
```

## Instalar e remover

Para instalar apenas os arquivos:

```bash
python3 scripts/install.py install
```

Para aplicar o tema no Shell/GTK 3 e ativar as superfícies do GTK 4, primeiro instale e habilite a extensão GNOME **User Themes**. Depois execute:

```bash
python3 scripts/install.py install --gtk4 --apply
```

Desinstale antes de reinstalar com opções diferentes. Os imports do GTK 4 são adicionados ao CSS existente do usuário, preservando seu conteúdo. Eles também afetam aplicativos claros; por isso, use a preferência de aparência escura. Reabra os aplicativos para carregar o CSS. Se o Shell não atualizar, encerre e entre novamente na sessão Wayland.

```bash
python3 scripts/install.py uninstall
```

A restauração recupera os arquivos e as configurações anteriores quando os valores gerenciados continuam intactos, preservando edições posteriores do usuário. O estado da instalação fica em `~/.local/share/oxocarbon/`. Não mova uma instalação ativa antes de removê-la.

Para verificar o instalador em diretórios isolados:

```bash
python3 scripts/install.py install --gtk4 --data-dir /tmp/quiet-data --config-dir /tmp/quiet-config
python3 scripts/install.py uninstall --data-dir /tmp/quiet-data --config-dir /tmp/quiet-config
```

## Aplicativos Flatpak GTK

Depois de instalar o tema:

```bash
python3 scripts/install.py flatpak-enable
# Desfazer o compartilhamento:
python3 scripts/install.py flatpak-disable
```

Isso concede acesso global de usuário, somente para leitura, à configuração GTK e ao tema instalado para Flatpaks atuais e futuros. O CSS existente e as permissões não relacionadas são preservados. Feche completamente e reabra os aplicativos. Versões dos runtimes e estilos próprios dos aplicativos podem produzir diferenças; aplicativos Qt/Electron mantêm seus próprios mecanismos de aparência. Consulte a [integração do Flatpak com o desktop](https://docs.flatpak.org/en/latest/desktop-integration.html#theming).

## Aplicar as configurações aprovadas

As decisões de design ficam apenas nas [diretrizes](docs/guidelines.md). O helper implementa essas regras diretamente, sem ler um formulário ou arquivo de preferências do projeto:

```bash
python3 scripts/install.py apply-preferences
python3 scripts/install.py restore-preferences
```

Ele seleciona os ícones Adwaita, instala o CSS gerado, desativa o tema próprio do ArcMenu e configura cantos e sombras compatíveis somente quando a extensão correspondente já está ativa. Preserva a barra superior nativa, a cor de destaque, as fontes, o wallpaper e as configurações de acessibilidade. Nenhuma extensão é instalada automaticamente.

Os nomes dos comandos e o registro local de backup continuam compatíveis com instalações anteriores. A desinstalação completa inclui a restauração dessas configurações. Reabra os aplicativos depois de mudar o CSS ou os ícones.

## Steam / AdwSteamGtk

A integração opcional usa o mecanismo Custom CSS do AdwSteamGtk sobre o Adwaita for Steam:

```bash
python3 scripts/steam.py enable
# Depois de editar src/steam.css:
python3 scripts/steam.py refresh
# Restaurar o CSS e as opções anteriores:
python3 scripts/steam.py disable
```

As opções e o CSS personalizado existentes são preservados; o instalador oficial reaplica a integração. Reinicie a Steam quando conveniente. Depois de mudar a cor de destaque do GNOME, atualize a integração. O conteúdo web da loja, comunidade e perfis tem limitações próprias de estilo. Verificado com AdwSteamGtk 0.9.0. Consulte o [Adwaita for Steam](https://github.com/tkashkin/Adwaita-for-Steam) e o [Custom CSS](https://github.com/Foldex/AdwSteamGtk/wiki/Custom-CSS).

## Prévia e documentação

```bash
python3 scripts/preview.py
python3 scripts/preview.py --output assets/gtk4-blue.png
python3 scripts/preview.py --accent purple --output assets/gtk4-purple.png
```

A variante roxa vale apenas para a janela de demonstração; o CSS distribuído não fixa uma cor de destaque. As prévias GTK precisam de uma sessão gráfica.

Para abrir uma sessão GNOME isolada em uma janela:

```bash
toolbox run --container Code python3 scripts/nested.py
```

Requer GNOME Shell 50, Mutter Devkit e `dbus-run-session`. Uma sessão D-Bus própria e um perfil em `.preview-session/` mantêm a configuração separada do desktop principal. Consulte `.preview-session/nested.log` para diagnóstico; para sair, use `Alt+F2` e execute `debugexit`. Veja as [instruções de sessão aninhada do GNOME](https://github.com/GNOME/gnome-shell/blob/main/docs/building-and-running.md#running-a-nested-instance).

O README e o guia HTML ficam em português; as diretrizes e instruções para agentes ficam em inglês. `scripts/render-guide.py` atualiza as imagens incorporadas no HTML, preservando o texto em português. As ferramentas opcionais de ilustração estão descritas nas diretrizes. Nenhum PDF é gerado.

## Arquivos e licenças

- `docs/`: instruções para agentes, regras em inglês e guia ilustrado em português.
- `src/`: estilos editáveis; `build/`: tema gerado e manifesto.
- `scripts/`: geração, instalação, integrações, validação e manutenção do guia.
- `assets/`: diagramas do guia e capturas reais de GTK.
- `licenses/`: [licença MIT](licenses/MIT) do código original, [LGPL-2.1](licenses/LGPL-2.1) dos estilos derivados e avisos do pacote GNOME Shell.

`scripts/package.py` gera um arquivo com os fontes e o tema, acompanhado de checksum, em `dist/`, ignorado pelo Git. O CSS gerado do Shell mantém a licença dos estilos de origem e usa os recursos da versão correspondente do GNOME Shell instalado. O pacote inclui os estilos e o gerador necessários para reproduzir as modificações.
