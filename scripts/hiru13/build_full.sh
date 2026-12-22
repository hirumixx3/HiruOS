#!/bin/bash
cd ~/evox_r8q
export USE_CCACHE=1 CCACHE_DIR=~/ccache CCACHE_EXEC=/usr/bin/ccache
source build/envsetup.sh >/dev/null 2>&1
lunch lineage_r8q-cp2a-user
export BUILD_USERNAME=hirumisu_pro_dev BUILD_HOSTNAME=hiruos
echo "BUILD_START $(date -u +%FT%TZ)"
m evolution -j8
echo "BUILD_RC=$? $(date -u +%FT%TZ)"
ls -lh out/target/product/r8q/HiruOS*1.3*.zip 2>/dev/null
md5sum out/target/product/r8q/HiruOS*1.3*.zip 2>/dev/null
sha256sum out/target/product/r8q/HiruOS*1.3*.zip 2>/dev/null
