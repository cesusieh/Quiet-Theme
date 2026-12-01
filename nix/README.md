# Módulo Nix / Home Manager

Opcional. A flake na raiz exporta o núcleo GTK como pacote e um módulo do Home Manager. Funciona em qualquer desktop (Hyprland, GNOME e outros) e substitui o `install.sh`.

- `packages.x86_64-linux.gtk` (também `default`): só os recursos de GTK 3/4 e as licenças.
- `homeModules.gtk`: módulo opt-in.

```nix
inputs.quiet-theme = {
  url = "git+ssh://git@github.com/cesusieh/quiet-theme.git";
  inputs.nixpkgs.follows = "nixpkgs";
};
```

```nix
{
  imports = [ inputs.quiet-theme.homeModules.gtk ];

  quiet.gtk.enable = true;
  # quiet.gtk.package = inputs.quiet-theme.packages.${pkgs.system}.gtk;
  # quiet.gtk.preferDark = true;
}
```

O módulo seleciona `Oxocarbon` para o GTK 3, põe o import do GTK 4 antes das regras do usuário em `gtk.gtk4.extraCss` e pede a aparência escura pelo dconf. `gtk.gtk3.enable = false` e `gtk.gtk4.enable = false` são respeitados.

No Hyprland, a preferência escura do dconf só chega ao libadwaita se o sistema tiver o dconf ativo (`programs.dconf.enable = true` no NixOS) e o `xdg-desktop-portal-gtk` instalado ao lado do portal do Hyprland.

O acesso ao repositório privado vem do Git/SSH do consumidor; não ponha credenciais na URL nem caminhos locais no lockfile.

```bash
nix build .#gtk --no-link
nix flake check
```

Os testes do módulo usam Home Manager `6eb2d33d1d0c95a37ef6443c88e6c1686012ee8b`, Nixpkgs `ac588ef1c914865dad517b337ea0eb9694a4021c` e `home.stateVersion = "25.05"`.
