# Registro de validação — 30/10/2026

## Verificado neste ambiente

- GNOME Shell 50.6, GTK 4.22, libadwaita 1.9.
- Extração do CSS escuro e recursos do Shell via Gio.Resource.
- Build completo, sem dependências baixadas da rede.
- Parsing dos arquivos GTK 3 e GTK 4 pelos próprios parsers GTK, sem erros de CSS. GTK 3 emite avisos de ícones porque não há display acessível.
- Referências dinâmicas `-st-accent-color` e `-st-accent-fg-color` preservadas no Shell.
- Instalação e remoção com tema anterior e CSS anterior em diretório temporário.
- Preservação de alterações posteriores ao CSS e remoção do import gerenciado.
- Sintaxe Python compilada.
- Composição ilustrativa renderizada em PNG e inspecionada. Ela não valida a aparência do tema instalado.

## Bloqueios observados antes da liberação de acesso

- `toolbox list`: falha ao obter a versão do Podman.
- `podman version`: tentativa de alterar o sticky bit de `/run/user/1000/libpod`, montado somente para leitura.
- Sessão isolada: `dbus-run-session` não está instalado.
- `gtk4-broadwayd :5`: criação do socket negada pelo ambiente.
- GTK não consegue obter o display Wayland/X11 atual neste sandbox.

Esses bloqueios ocorreram no sandbox inicial. Após a liberação de acesso, a sessão em janela foi iniciada; veja o registro abaixo. Não há afirmação de cobertura visual universal ou suporte a versões anteriores do Shell.

## Teste visual a executar numa sessão funcional

- [ ] Painel e overview: estado normal, hover, foco, busca e seleção.
- [ ] Configurações rápidas: ativo/inativo, submenus, sliders e navegação por teclado.
- [ ] Notificações, calendário, mensagens e diálogos do Shell.
- [ ] Arquivos/libadwaita: cabeçalhos, sidebar, seleção, popovers e janelas sem foco.
- [ ] Aplicativos GTK 3: seleção, menus, campos de entrada e botões sugeridos/destrutivos.
- [ ] Accent color Azul e outra escolha do GNOME, sem reiniciar a sessão.
- [ ] Texto, controles desabilitados e foco em diferentes escalas de tela.
- [ ] Ptyxis com paleta Oxocarbon Dark integrada e seus 16 valores ANSI intactos.
- [ ] Desinstalação e retorno às preferências anteriores no desktop real.

A cápsula musical e um conjunto próprio de ícones não fazem parte desta versão.

## Sessão em janela iniciada após liberação — 30/10/2026

- Toolbox `Code` acessível, com GNOME Shell 50.6, Mutter Devkit e dbus-run-session.
- Sessão iniciada por `toolbox run --container Code python3 scripts/nested.py`.
- Log confirmou `Oxocarbon preview theme loaded` e `GNOME Shell started`.
- D-Bus confirmou extensão `oxocarbon-preview@local` habilitada, estado 1 (ativa), sem erro.
- Janela de prévia GTK iniciada no display Wayland da sessão aninhada.
- Perfil separado em `.preview-session/`; preferências da sessão principal não alteradas.
- Avisos de AT-SPI, portais e autenticação aparecem nessa sessão parcial. O teste visual completo continua pendente.

## Integração Flatpak — 30/10/2026

- Regra global de usuário habilitada para leitura de GTK 3, GTK 4 e da pasta Oxocarbon.
- Acesso e proteção contra escrita confirmados de dentro dos sandboxes do Bazaar (GNOME 51), Flatseal (GNOME 50), Warehouse (GNOME 49), Editor de Texto (Fedora f45) e LibreOffice (Freedesktop 25.08).
- Acesso inclui tanto o arquivo de CSS inicial quanto o arquivo importado do tema.
- Ciclos de habilitar/desabilitar exercitados com instalação Flatpak em diretório temporário: restauração exata dos overrides prévios e preservação de permissões/CSS alterados posteriormente.
- Os aplicativos existentes precisam ser reiniciados; essa verificação de acesso não substitui revisão visual de cada aplicativo.

## Perfil do formulário — 31/10/2026

- Respostas completas preservadas em `preferences/approved.json` e vinculadas ao build por SHA-256.
- Parsing GTK 3/4 aprovado após os ajustes planos, raios, seleção e progresso.
- Perfil testado em diretórios temporários com backend GSettings keyfile: restauração de CSS e tema de ícones anteriores, variantes aninhadas das extensões e preservação de preferências editadas depois da aplicação.
- Aplicação real: 23 arquivos e 10 preferências atualizados; nenhuma extensão ausente.
- User Themes recarregada e confirmada ativa. Logs não mostraram erro de parsing do novo tema.
- Prévia real GTK 4 capturada e inspecionada em `preview/approved-gtk4.png`: fundo #161616, superfícies planas, foco visível, ações preenchidas e estados inativos.
- SVG de pasta original renderizado e inspecionado. Demais ícones herdam Adwaita.
- Recursos que dependem de cada aplicativo ou do fornecimento de capas permanecem explicitados no relatório de implementação.

## Guia 1.1 e menus de contexto — 31/10/2026

- Raio base reduzido de 16 para 12 px em Shell, GTK 3, GTK 4 e na extensão de cantos. Margens, padding, dimensões de ícones e menus do Shell de 24 px preservados.
- Registro do perfil atualizado somente para os arquivos/preferências ainda gerenciados, preservando os backups de restauração.
- Menus GTK cobrem separadores e bordas de seção em listas. Captura real de GtkPopoverMenu confirma grupos sem linhas, atalhos legíveis e estados desabilitados preservados.
- Markdown sem imagens; oito figuras inseridas apenas no HTML/PDF de leitura, com seis esquemas e duas capturas reais.

## Documentação em HTML e Markdown — 31/10/2026

- Símbolo da marca alinhado sem rotação, com proporção única de 24 px nos dois HTMLs.
- Entregáveis consolidados: HTML ilustrado para leitura e GUIDELINES.md textual para agentes.
- Exportador e cópias PDF removidos por decisão do usuário; registros anteriores de validação do PDF são históricos.
- Regras atuais do ArcMenu registradas, incluindo a fonte local de 16 px.

## Integração Steam — 31/10/2026

- Identificado AdwSteamGtk 0.9.0 com Adwaita for Steam já instalado na Steam Flatpak.
- Custom CSS do usuário preservado; bloco Oxocarbon incluído, e opção `prefs-install-custom-css` habilitada com backup do estado anterior.
- Instalador do AdwSteamGtk executado; confirmado `custom.css` na instalação e import em `adwaita/config.css`.
- Chromium verificou a cascata real de `base.min.css`, `config.css` e `main.min.css` da instalação: cores, raio de 12 px e variáveis de sombras planas aplicados.
- Nenhum jogo/processo Steam foi encerrado. Verificação visual no cliente Steam depende de reiniciar o cliente; a verificação de CSS não é uma captura da Steam.
