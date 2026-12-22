#!/bin/bash
cd ~/evox_r8q
apply_patch(){ repo=$1; patch=$2; echo "=== PATCH $patch -> $repo"; if git -C "$repo" apply --reverse --check ~/uploads/patches/$patch 2>/dev/null; then echo "JA APLICADO $patch"; elif git -C "$repo" am ~/uploads/patches/$patch; then echo "OK $patch"; else git -C "$repo" am --abort 2>/dev/null; echo "FALHOU $patch"; git -C "$repo" apply --check ~/uploads/patches/$patch; fi; }
apply_patch device/samsung/r8q r8q-device.patch
apply_patch device/samsung/r8q r8q-device-cast-wfd.patch
apply_patch kernel/mainline/sm8250 r8q-kernel.patch
apply_patch device/mainline/qcom-common qcom-common.patch
apply_patch build/soong build-soong.patch
apply_patch hardware/interfaces hardware-interfaces.patch
apply_patch packages/apps/Settings settings.patch
apply_patch vendor/gms vendor-gms.patch
apply_patch vendor/lineage vendor-lineage.patch
echo "=== EXCLUIDOS (conflito Trebuchet padrao): r8q-device-launcher-google.patch vendor-gms-launcher-google.patch"
# FOD blobs
mkdir -p /tmp/fppkg && tar xzf ~/uploads/fp_pkg.tar.gz -C /tmp/fppkg
mkdir -p device/samsung/r8q/fingerprint
cp -a /tmp/fppkg/fp_pkg/fingerprint/blobs device/samsung/r8q/fingerprint/
ls device/samsung/r8q/fingerprint/blobs/bin/hw/ device/samsung/r8q/fingerprint/blobs/lib64/hw/
# Launcher nav_fix6
mkdir -p device/samsung/r8q/launcher
cp ~/uploads/Launcher3QuickStep.apk device/samsung/r8q/launcher/
md5sum device/samsung/r8q/launcher/Launcher3QuickStep.apk
cat > device/samsung/r8q/launcher/Android.bp <<'EOF'
// Launcher Trebuchet nav_fix6 do Hirumisu (MD5 ef196c44ef34856ba9bc9f6700578775),
// re-assinado na build com a chave hirumi platform.
android_app_import {
    name: "Launcher3QuickStepHirumisu",
    apk: "Launcher3QuickStep.apk",
    certificate: "platform",
    privileged: true,
    product_specific: true,
    overrides: ["Launcher3QuickStep", "Launcher3", "NexusLauncherRelease"],
    dex_preopt: {
        enabled: false,
    },
}
EOF
# Chaves hirumi -> security (platform/releasekey/etc)
# (redigido no snapshot publico: as chaves privadas nao sobem pro GitHub;
#  coloque as suas .pk8/.x509.pem em build/make/target/product/security/)
ls build/make/target/product/security/releasekey* build/make/target/product/security/platform*
# Nexus fora (Trebuchet padrao)
sed -i '/NexusLauncherRelease \\/d' vendor/gms/gms_full.mk
grep -n NexusLauncherRelease vendor/gms/gms_full.mk || echo "Nexus removido do gms_full"
# privapp whitelist launcher (MANAGE_ACTIVITY_TASKS/READ_FRAME_BUFFER provados no nav_fix6)
mkdir -p device/samsung/r8q/configs/permissions
cat > device/samsung/r8q/configs/permissions/privapp-permissions-launcher3quickstep.xml <<'EOF'
<?xml version="1.0" encoding="utf-8"?>
<permissions>
    <privapp-permissions package="com.android.launcher3">
        <permission name="android.permission.MANAGE_ACTIVITY_TASKS"/>
        <permission name="android.permission.READ_FRAME_BUFFER"/>
        <permission name="android.permission.BIND_APPWIDGET"/>
        <permission name="android.permission.WRITE_SECURE_SETTINGS"/>
        <permission name="android.permission.STATUS_BAR"/>
        <permission name="android.permission.START_TASKS_FROM_RECENTS"/>
        <permission name="android.permission.STOP_APP_SWITCHES"/>
        <permission name="android.permission.CONTROL_REMOTE_APP_TRANSITION_ANIMATIONS"/>
        <permission name="android.permission.BROADCAST_CLOSE_SYSTEM_DIALOGS"/>
        <permission name="android.permission.GET_ACCOUNTS_PRIVILEGED"/>
        <permission name="android.permission.ACCESS_SHORTCUTS"/>
        <permission name="android.permission.REQUEST_TASK_HANDOFF"/>
    </privapp-permissions>
</permissions>
EOF
grep -q privapp-permissions-launcher3quickstep device/samsung/r8q/device.mk || cat >> device/samsung/r8q/device.mk <<'EOF'

# Launcher Trebuchet nav_fix6: whitelist privapp completa (Hirumisu)
PRODUCT_COPY_FILES += \
    device/samsung/r8q/configs/permissions/privapp-permissions-launcher3quickstep.xml:$(TARGET_COPY_OUT_PRODUCT)/etc/permissions/privapp-permissions-launcher3quickstep.xml
EOF
echo "=== device.mk tail"; tail -8 device/samsung/r8q/device.mk
