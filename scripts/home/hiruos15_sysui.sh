#!/bin/bash
cd ~/evox_r8q
export USE_CCACHE=1 CCACHE_DIR=~/ccache CCACHE_EXEC=/usr/bin/ccache
source build/envsetup.sh >/dev/null 2>&1
lunch lineage_r8q-cp2a-user >/dev/null 2>&1
export BUILD_USERNAME=hirumisu_pro_dev BUILD_HOSTNAME=hiruos
echo "SYSUI_START $(date -u +%FT%TZ)"
m SystemUI -j8
echo "SYSUI_RC=$? $(date -u +%FT%TZ)"
