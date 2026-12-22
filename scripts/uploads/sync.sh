#!/bin/bash
set -x
mkdir -p ~/evox_r8q ~/uploads
cd ~/evox_r8q
git config --global user.email "hirumisu@r8q"
git config --global user.name "Hirumisu"
if [ ! -d .repo ]; then
  repo init -u https://github.com/Evolution-X/manifest.git -b cnb --git-lfs --depth=1
fi
mkdir -p .repo/local_manifests
cp ~/uploads/r8q.xml .repo/local_manifests/r8q.xml
repo sync -c -j8 --force-sync --no-clone-bundle --no-tags
echo "SYNC_RC=$?"
