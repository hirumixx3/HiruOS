#!/bin/bash
set -e
cd ~/evox_r8q
ICONS=~/hiru12/hiruos_icons_v3
BK=~/hiru12/backup_icons_1.1
mkdir -p "$BK"
apply() { # icon_name dest_res_dir [prefix]
  local name=$1 dest=$2 prefix=${3:-ic_launcher}
  mkdir -p "$dest/drawable-xxxhdpi"
  for layer in background foreground monochrome; do
    local f="$dest/drawable-xxxhdpi/${prefix}_${layer}.png"
    [ -f "$f" ] && cp -a "$f" "$BK/$(echo $f | tr / _)"
    cp "$ICONS/$name/ic_launcher_${layer}.png" "$f"
    echo "$name -> $f $(md5sum $f | cut -d' ' -f1)"
  done
}
apply camera     packages/apps/Aperture/app/src/main/res
apply contacts   packages/apps/Contacts/res
apply clock      packages/apps/DeskClock/res
apply phone      packages/apps/Dialer/java/com/android/dialer/app/res
apply files      packages/apps/DocumentsUI/res
apply calendar   packages/apps/Etar/app/src/main/res
apply calculator packages/apps/ExactCalculator/res
apply photos     packages/apps/Gallery2/res
apply camera     packages/apps/Gallery2/res ic_launcher_camera
apply browser    packages/apps/Jelly/app/src/main/res
apply messages   packages/apps/Messaging/res
apply store      packages/apps/ThemeStore/res
apply hiruos     packages/apps/Settings/res ic_launcher_settings
apply hiruos     packages/apps/Evolver/res ic_launcher_evolver
# Glimpse (galeria): vetores -> png v3 photos
G=packages/apps/Glimpse/app/src/main/res
mkdir -p "$G/drawable-xxxhdpi"
for layer in background foreground monochrome; do
  cp "$ICONS/photos/ic_launcher_${layer}.png" "$G/drawable-xxxhdpi/ic_launcher_${layer}.png"
  rm -f "$G/drawable/ic_launcher_${layer}.xml"
done
echo "photos -> Glimpse"
# Settings extras: themed + flat
cp "$ICONS/hiruos/ic_launcher_monochrome.png" packages/apps/Settings/res/drawable-xxxhdpi/themed_icon_settings.png
cp "$ICONS/hiruos/preview_full.png" packages/apps/Settings/res/drawable-xxxhdpi/ic_launcher_settings.png
# Etar dias dinamicos estilo v3
cp ~/hiru12/cal_dyn/*.png packages/apps/Etar/app/src/main/res/drawable-xxxhdpi/
echo "cal_dyn -> Etar (62 arquivos)"
# Etar mipmap legacy densidades: preview_full reduzido
python3 - <<'PY'
from PIL import Image
im=Image.open("/home/hirumisu2301/hiru12/hiruos_icons_v3/calendar/preview_full.png")
base="packages/apps/Etar/app/src/main/res"
for dens,size in [("mdpi",48),("hdpi",72),("xhdpi",96),("xxhdpi",144),("xxxhdpi",192)]:
    for name in ("ic_launcher.png","ic_launcher_round.png"):
        im.resize((size,size),Image.LANCZOS).save(f"{base}/mipmap-{dens}/{name}")
print("etar legacy mipmaps ok")
PY
# DeskClock launcher_clock (tick) -> camadas v3 estaticas
cat > packages/apps/DeskClock/res/mipmap-anydpi/launcher_clock.xml <<'XML'
<?xml version="1.0" encoding="utf-8"?>
<!-- HiruOS 1.2: relogio v3 estatico tambem no icone tick do launcher -->
<adaptive-icon xmlns:android="http://schemas.android.com/apk/res/android">
    <background android:drawable="@drawable/ic_launcher_background" />
    <foreground android:drawable="@drawable/ic_launcher_foreground" />
    <monochrome android:drawable="@drawable/ic_launcher_monochrome" />
</adaptive-icon>
XML
echo "launcher_clock -> v3"
# Site/about: ic_evolver_about png HiruOS (remove vetor roxo)
cp -a packages/apps/Evolver/res/drawable/ic_evolver_about.xml "$BK/" 2>/dev/null || true
rm -f packages/apps/Evolver/res/drawable/ic_evolver_about.xml
mkdir -p packages/apps/Evolver/res/drawable-xxxhdpi
cp ~/hiru12/ic_evolver_about.png packages/apps/Evolver/res/drawable-xxxhdpi/ic_evolver_about.png
echo "site/about -> hiruos png $(md5sum packages/apps/Evolver/res/drawable-xxxhdpi/ic_evolver_about.png | cut -d' ' -f1)"
