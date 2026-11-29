#!/usr/bin/env bash
# Importe le décor en tuiles depuis un projet RPG Maker (doc §44).
#
#   ./scripts/decor-import.sh ~/Documents/RPGMV/Project1 [--simulation] [--remplacer]
#
# ⚠️ Projet MV, PAS MZ : le RTP de MZ a les mêmes noms de planches avec un autre dessin.
#
# Le projet vit sur l'hôte, la commande Symfony dans le conteneur : on copie data/,
# img/tilesets/ et seeds/decor-correspondance.json, on importe, on nettoie.
# Ensuite : ./scripts/content-dump.sh, et committer assets/tilesets/ dans le dépôt back.
set -euo pipefail
cd "$(dirname "$0")/.."

PROJET="${1:?Usage : $0 <dossier du projet RPG Maker> [--simulation] [--remplacer]}"
shift
[ -f "$PROJET/data/Tilesets.json" ] || { echo "Pas de data/Tilesets.json dans $PROJET" >&2; exit 1; }

CONTENEUR=symfony-backend
DEST=/tmp/rpgmaker-import
nettoyer() { docker exec "$CONTENEUR" rm -rf "$DEST"; }
trap nettoyer EXIT

docker exec "$CONTENEUR" rm -rf "$DEST"
docker exec "$CONTENEUR" mkdir -p "$DEST/img"
docker cp "$PROJET/data" "$CONTENEUR:$DEST/data"
docker cp "$PROJET/img/tilesets" "$CONTENEUR:$DEST/img/tilesets"
docker cp seeds/decor-correspondance.json "$CONTENEUR:$DEST/correspondance.json"

docker exec "$CONTENEUR" php bin/console app:decor:importer-rpgmaker "$DEST" \
  --correspondance="$DEST/correspondance.json" "$@"
