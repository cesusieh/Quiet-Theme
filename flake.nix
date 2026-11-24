{
  description = "Quiet Theme GTK package and Home Manager module";

  inputs = {
    nixpkgs.url = "github:NixOS/nixpkgs/ac588ef1c914865dad517b337ea0eb9694a4021c";

    home-manager = {
      url = "github:nix-community/home-manager/6eb2d33d1d0c95a37ef6443c88e6c1686012ee8b";
      inputs.nixpkgs.follows = "nixpkgs";
    };
  };

  outputs =
    { nixpkgs, home-manager, ... }:
    let
      supportedSystems = [ "x86_64-linux" ];
      forAllSystems = nixpkgs.lib.genAttrs supportedSystems;
      homeModule = import ./nix/home-module.nix;
      pkgsFor = system: import nixpkgs { inherit system; };
      packageFor = pkgs: pkgs.callPackage ./nix/package.nix { };
    in
    {
      packages = forAllSystems (
        system:
        let
          pkgs = pkgsFor system;
          gtk = packageFor pkgs;
        in
        {
          inherit gtk;
          default = gtk;
        }
      );

      homeModules.gtk = homeModule;

      checks = forAllSystems (
        system:
        let
          pkgs = pkgsFor system;
          gtk = packageFor pkgs;
          testHome = modules:
            home-manager.lib.homeManagerConfiguration {
              inherit pkgs;
              modules = [
                homeModule
                {
                  home.username = "quiet-test";
                  home.homeDirectory = "/home/quiet-test";
                  home.stateVersion = "25.05";
                }
              ] ++ modules;
            };
          enabled = testHome [ { quiet.gtk.enable = true; } ];
          disabled = testHome [ { } ];
          versionsDisabled = testHome [
            {
              quiet.gtk.enable = true;
              gtk.gtk3.enable = false;
              gtk.gtk4.enable = false;
            }
          ];
          replacement = pkgs.runCommand "quiet-gtk-replacement" { } ''
            mkdir -p "$out/share/themes/Oxocarbon/gtk-3.0"
            mkdir -p "$out/share/themes/Oxocarbon/gtk-4.0"
            touch "$out/share/themes/Oxocarbon/gtk-3.0/gtk.css"
            touch "$out/share/themes/Oxocarbon/gtk-4.0/gtk.css"
          '';
          replaced = testHome [
            {
              quiet.gtk.enable = true;
              quiet.gtk.package = replacement;
            }
          ];
          composed = testHome [
            {
              quiet.gtk.enable = true;
              gtk.gtk4.extraCss = "/* user css */";
            }
          ];
          gtkDisabled = testHome [
            {
              quiet.gtk.enable = true;
              gtk.enable = false;
            }
          ];
          lightPreference = testHome [
            {
              quiet.gtk.enable = true;
              quiet.gtk.preferDark = false;
            }
          ];
          gtkDisabledEvaluation = builtins.tryEval gtkDisabled.activationPackage.drvPath;
          enabledCss = enabled.config.gtk.gtk4.extraCss;
          replacedCss = replaced.config.gtk.gtk4.extraCss;
          cssBeforeUserRules = builtins.head (
            nixpkgs.lib.splitString "/* user css */" composed.config.gtk.gtk4.extraCss
          );
          containsWithoutContext = needle: haystack:
            nixpkgs.lib.hasInfix
              (builtins.unsafeDiscardStringContext needle)
              (builtins.unsafeDiscardStringContext haystack);
        in
        {
          package = gtk;

          home-module = pkgs.runCommand "quiet-home-module-check" { } ''
            ${
              assert enabled.config.gtk.enable;
              assert enabled.config.gtk.gtk3.theme.name == "Oxocarbon";
              assert enabled.config.gtk.gtk3.theme.package == gtk;
              assert containsWithoutContext "${gtk}/share/themes/Oxocarbon/gtk-4.0/gtk.css" enabledCss;
              assert containsWithoutContext "${gtk}/share/themes/Oxocarbon/gtk-4.0/gtk.css" cssBeforeUserRules;
              assert enabled.config.dconf.settings."org/gnome/desktop/interface".color-scheme == "prefer-dark";
              assert !disabled.config.gtk.enable;
              assert disabled.config.gtk.gtk3.theme == null;
              assert disabled.config.gtk.gtk4.extraCss == "";
              assert versionsDisabled.config.gtk.gtk3.theme == null;
              assert versionsDisabled.config.gtk.gtk4.extraCss == "";
              assert replaced.config.gtk.gtk3.theme.package == replacement;
              assert containsWithoutContext "${replacement}/share/themes/Oxocarbon/gtk-4.0/gtk.css" replacedCss;
              assert !gtkDisabledEvaluation.success;
              assert !(lightPreference.config.dconf.settings."org/gnome/desktop/interface" ? color-scheme);
              "touch $out"
            }
          '';
        }
      );
    };
}
