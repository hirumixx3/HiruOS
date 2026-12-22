#!/bin/bash
cd ~/evox_r8q
pip3 install --user -q mako 2>&1 | tail -2
python3 -c "import mako; print('mako ok')"
source build/envsetup.sh > ~/envsetup.log 2>&1; echo "envsetup rc=$?"
grep -E "r8q:|ERROR|skipping" ~/envsetup.log | head -n 100
echo ===KEYS-DIR===
ls build/make/target/product/security/ | head -n 30
echo ===GMS-NEXUS===
grep -n "NexusLauncher\|SetupWizardPixel\|GoogleDialer\|PrebuiltBugle\|GoogleContacts" vendor/gms/gms_full.mk | head
echo ===PRIVAPP===
grep -rln "Launcher3QuickStep" device/samsung/r8q vendor/lineage/config frameworks/base/data/etc 2>/dev/null | head -20
find device/samsung/r8q -iname "*privapp*" -o -iname "*permissions*.xml" | head -20
echo ===OVERLAYS===
find device/samsung/r8q/overlays device/samsung/r8q/rro_overlays -type f | head -40
echo ===NAV-OVERLAY===
find frameworks/base -path "*NavigationBarMode*" -name "AndroidManifest.xml" | head; grep -rn "def_navigation_mode\|navigation_mode" frameworks/base/packages/SettingsProvider/res/values/defaults.xml 2>/dev/null
echo ===SELINUX-DRM===
grep -rn "vendor_sysfs_drm" device/mainline/common device/samsung/r8q device/mainline/qcom-common 2>/dev/null | head
echo ===NFC-CONFIG===
grep -n "NFC\|RFKILL\|S3FWRN\|PN547\|NXP" device/samsung/r8q/configs/kernel/r8q.config; cat device/samsung/r8q/configs/modprobe/modules.load.normal
echo ===KSU-IN-TREE===
grep -rn "CONFIG_KSU\|KernelSU" device/samsung/r8q/configs/kernel/r8q.config kernel/mainline/sm8250/drivers/Kconfig 2>/dev/null | head
echo ===HOME-ROLE===
grep -rn "config_defaultHome\|default.*HOME\|Launcher3" frameworks/base/core/res/res/values/config.xml vendor/lineage/config/common.mk 2>/dev/null | head
