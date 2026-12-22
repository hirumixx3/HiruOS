#!/bin/bash
cd ~/evox_r8q
export USE_CCACHE=1
export CCACHE_DIR=~/ccache
export CCACHE_EXEC=/usr/bin/ccache
source build/envsetup.sh
lunch lineage_r8q-cp2a-user
export BUILD_USERNAME=hirumisu_pro_dev
export BUILD_HOSTNAME=hiruos
echo "BUILD_START $(date -u +%FT%TZ)"
m evolution -j8
echo "BUILD_RC=$? $(date -u +%FT%TZ)"
ls -lh out/target/product/r8q/HiruOS*.zip 2>/dev/null
md5sum out/target/product/r8q/HiruOS-17.0-*-r8q-1.2-Unofficial.zip 2>/dev/null
sha256sum out/target/product/r8q/HiruOS-17.0-*-r8q-1.2-Unofficial.zip 2>/dev/null
