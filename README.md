# Vyft Ltd registry

Applications pour Slura OS, installables depuis ShiMarket.

| App | Description |
|---|---|
| ShiTicTacToe | Morpion contre Slura ou à deux |
| ShiBlocks | Puzzle de blocs qui tombent |
| ShiMahjong | Mahjong solitaire, donnes toujours résolubles |
| Nacre | Cadran de montre rose clair (ShiUIWear) |

## Installer

Dans ShiMarket, ouvrir **Registry** et saisir la source :

```
vylte-finuka/vyft_ltd_registry
```

Si ce dépôt est privé, saisir aussi une clé d'accès GitHub limitée à la lecture
de ce dépôt.

## Contenu

- `registry/index.txt` : catalogue, une ligne par paquet et par architecture
- `registry/apps/amd64`, `registry/apps/arm64` : paquets `.marep` signés
- `registry/icons` : icônes affichées par ShiMarket
- `sources` : code Mara des apps
- `tools/gen_projects.py` : génère les fichiers communs et les images des jeux

## Publier une nouvelle version

Augmenter `version` dans le `Maraset.yaml` du jeu, puis lancer l'outil de
publication du dépôt Slura et pousser le résultat :

```
python tools/registry/publish_registry.py --arch all --public --out <ce dépôt>/registry --from <ce dépôt>/sources/ShiMahjong.marep
```

La signature demande la clé privée de l'éditeur, qui ne doit jamais être
ajoutée à ce dépôt.

© 2026 Vyft Ltd
