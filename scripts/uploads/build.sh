#!/bin/bash
cd ~/evox_r8q
export USE_CCACHE=1
export CCACHE_DIR=~/ccache
export CCACHE_EXEC=/usr/bin/ccache
ccache -M 50G >/dev/null 2>&1
export BUILD_USERNAME=hirumisu
source build/envsetup.sh
lunch lineage_r8q-cp2a-user
echo "BUILD_START $(date -u +%FT%TZ)"
m evolution -j8
echo "BUILD_RC=$? $(date -u +%FT%TZ)"
ls -lh out/target/product/r8q/*.zip 2>/dev/null
