#!/bin/bash
cd ~/evox_r8q
cp .repo/local_manifests/r8q.xml ~/r8q-mainline.xml.bak
cp ~/r8q-downstream.xml .repo/local_manifests/r8q.xml
rm -rf device/mainline hardware/mainline kernel/mainline vendor/mainline   external/drm_hwcomposer-upstream external/libdisplay-info-upstream   external/libdrm-upstream external/mesa external/minigbm-upstream   prebuilts/mesa-build-dep prebuilts/bootmgr packages/apps/DisplayModes   external/linux-firmware-mainline external/libqrencode external/mainline-hw-deps   hardware/sony/timekeep external/dbus external/ModemManager   vendor/samsung/r8q-firmware hardware/linaro/libpm   device/samsung/r8q hardware/samsung
echo "SWAP_RM_OK $(date -u +%FT%TZ)"
repo sync -c -j8 --force-sync --no-clone-bundle --no-tags   device/samsung/r8q device/samsung/sm8250-common kernel/samsung/sm8250   hardware/samsung hardware/samsung_slsi/nfc   vendor/samsung/r8q vendor/samsung/sm8250-common
echo "SYNC_RC=$? $(date -u +%FT%TZ)"
ls device/samsung/r8q/lineage_r8q.mk kernel/samsung/sm8250/Makefile vendor/samsung/r8q/r8q-vendor.mk 2>&1
grep -m3 -E "^VERSION|^PATCHLEVEL|^SUBLEVEL" kernel/samsung/sm8250/Makefile
