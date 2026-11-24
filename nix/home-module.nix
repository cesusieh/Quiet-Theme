{
  config,
  lib,
  pkgs,
  ...
}:

let
  cfg = config.quiet.gtk;
  defaultPackage = pkgs.callPackage ./package.nix { };
  gtk4Css = "${cfg.package}/share/themes/Oxocarbon/gtk-4.0/gtk.css";
in
{
  options.quiet.gtk = {
    enable = lib.mkEnableOption "Quiet Theme integration for GTK 3 and GTK 4";

    package = lib.mkOption {
      type = lib.types.package;
      default = defaultPackage;
      defaultText = lib.literalExpression "pkgs.callPackage ./nix/package.nix { }";
      description = "Quiet Theme package to use.";
    };

    preferDark = lib.mkOption {
      type = lib.types.bool;
      default = true;
      description = "Whether to request the system dark appearance preference through dconf.";
    };
  };

  config = lib.mkIf cfg.enable (lib.mkMerge [
    {
      gtk.enable = lib.mkDefault true;

      assertions = [
        {
          assertion = config.gtk.enable;
          message = "quiet.gtk.enable requires gtk.enable; remove an explicit gtk.enable = false or disable Quiet GTK integration.";
        }
      ];
    }

    (lib.mkIf config.gtk.gtk3.enable {
      gtk.gtk3.theme = {
        name = "Oxocarbon";
        package = cfg.package;
      };
    })

    (lib.mkIf config.gtk.gtk4.enable {
      gtk.gtk4.extraCss = lib.mkBefore ''
        /* Quiet Theme: managed import */
        @import url("file://${gtk4Css}");
      '';
    })

    (lib.mkIf cfg.preferDark {
      dconf.settings."org/gnome/desktop/interface".color-scheme = lib.mkDefault "prefer-dark";
    })
  ]);
}
