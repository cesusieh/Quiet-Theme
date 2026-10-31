# Aplicação das respostas — 31/10/2026

Origem: `approved.json`, exportado pelo usuário em 30/10. O arquivo original foi preservado. O perfil foi aplicado com registro reversível em `~/.local/share/oxocarbon/preferences.json`.

| Escolha | Resultado |
| --- | --- |
| Accent color: manter | Preferência existente preservada; CSS continua dinâmico. |
| Densidade confortável | Padding confortável do Shell mantido; nenhum modo compacto aplicado. |
| Cantos suaves | Menus 24 px; cartões, OSD e janelas 12 px; controles mantêm os raios adequados a cada widget. Rounded Window Corners ajustado para 12 px. |
| Profundidade plana | Sombras de menus, cartões, popovers, OSD e janelas GTK removidas. Opacidade das sombras da extensão de cantos arredondados zerada. |
| Não adicionar vidro | Superfícies sólidas. Nenhuma extensão de blur instalada ou habilitada. |
| Tipografia do sistema | Fontes existentes preservadas. |
| Seleção neutra | Cinza em listas, grades e barras laterais GTK; foco continua identificado pela accent color. Seleção de texto mantém o comportamento nativo. |
| Ações preenchidas | Ações sugeridas usam as cores nativas de accent background/foreground; semântica destrutiva preservada. |
| Campos discretos | Campos com cantos suaves e foco nativo visível. |
| Switches e filtros | Estados ativos nativos mantidos; nenhuma substituição de controles por código próprio. |
| Menus sem divisores | Divisores decorativos transparentes no Shell e nos popovers/barras laterais GTK. Espaçamento e navegação preservados. |
| OSD discreto | Ícone 18 px, padding menor e trilha contínua de 4 px. O preenchimento usa a accent color direta, conforme o ajuste posterior ao formulário. |
| Notificação silenciosa | Tratamento visual plano e neutro. Não altera sons, entrega, modo Não Perturbe ou ações necessárias das notificações. Ações reais dos aplicativos permanecem acessíveis. |
| Música com capa | Capa de 68 px no cartão MPRIS nativo. Depende de o player fornecer a imagem. Não cria uma segunda extensão/cápsula de música. |
| Estado vazio contemplativo | Preferência registrada. Depende do conteúdo de cada aplicativo; não removemos botões de criação, conexão ou recuperação por CSS global. |
| Progresso contínuo | GTK com trilha de 4 px e cantos suaves; comportamento determinado pelo aplicativo preservado. |
| Cores semânticas | Cores nativas de aviso, sucesso e erro preservadas. Não convertemos conteúdo de aplicativos em decoração monocromática. |
| Barra padrão | Decisão posterior em 31/10 substitui o painel flutuante. Overrides do painel removidos; aparência do Dash to Panel restaurada ao padrão, preservando extensão, posição e itens. |
| Ícones Adwaita | Decisão posterior em 31/10 substitui as pastas cinza do formulário. O conjunto próprio foi removido; usar Adwaita integralmente. |
| Movimento suave | Transições CSS de 220 ms em controles; preferência de movimento reduzido respeitada no GTK 4. Animações comandadas pelo aplicativo/Shell continuam nativas. |
| Não adicionar wallpaper | Wallpaper atual preservado. |

## Reaplicar e desfazer

Após instalar o tema e gerar os recursos:

```bash
python3 scripts/install.py apply-preferences
python3 scripts/install.py restore-preferences
```

Para inspecionar antes de aplicar: `python3 scripts/preferences.py apply --dry-run`. O perfil recusa reaplicação enquanto existir um registro ativo, para não sobrescrever o estado anterior. O build inclui o hash das respostas aprovadas.

A restauração recupera os arquivos e preferências anteriores quando ainda correspondem aos valores aplicados. Edições posteriores são preservadas. A desinstalação completa também restaura o perfil antes de remover o tema.

Reabra os aplicativos GTK e Flatpak para carregar CSS e ícones. A prévia `preview/approved-gtk4.png` é uma captura real de widgets GTK/libadwaita, feita após aplicar o perfil.
