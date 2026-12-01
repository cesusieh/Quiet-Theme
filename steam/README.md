# Módulo Steam

Opcional. Aplica as superfícies Quiet na Steam pelo mecanismo Custom CSS do [AdwSteamGtk](https://github.com/Foldex/AdwSteamGtk/wiki/Custom-CSS), sobre o [Adwaita for Steam](https://github.com/tkashkin/Adwaita-for-Steam). Funciona em qualquer desktop. Verificado com AdwSteamGtk 0.9.0 (Flatpak).

## Ativar

```bash
dir=~/.var/app/io.github.Foldex.AdwSteamGtk/config/AdwSteamGtk
mkdir -p "$dir"
cat steam/steam.css >> "$dir/custom.css"
flatpak run --command=gsettings io.github.Foldex.AdwSteamGtk \
  set io.github.Foldex.AdwSteamGtk prefs-install-custom-css true
flatpak run io.github.Foldex.AdwSteamGtk --install
```

O `>>` acrescenta o tema ao fim do CSS existente, preservando o que já estiver lá. Reinicie a Steam quando for conveniente.

## Atualizar ou remover

Edite `custom.css` e troque ou apague o bloco `:root` que contém `--quiet-steam-profile` (em instalações antigas, `--oxocarbon-steam-profile`). Depois rode de novo `flatpak run io.github.Foldex.AdwSteamGtk --install`. Para desligar de vez, defina `prefs-install-custom-css` como `false`.

A loja, a comunidade e os perfis são páginas web e têm limites próprios de estilo.
