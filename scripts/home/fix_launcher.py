import pathlib
root=pathlib.Path.home()/"evox_r8q"
dm=root/"device/samsung/r8q/device.mk"; s=dm.read_text()
if "Launcher3QuickStepHirumisu" not in s:
    s += """
# HiruOS: Trebuchet nav_fix6 (Hirumisu) como launcher do sistema
PRODUCT_PACKAGES += \\
    Launcher3QuickStepHirumisu

PRODUCT_COPY_FILES += \\
    $(LOCAL_PATH)/configs/permissions/privapp-permissions-launcher3quickstep.xml:$(TARGET_COPY_OUT_PRODUCT)/etc/permissions/privapp-permissions-launcher3quickstep.xml
"""
    dm.write_text(s); print("OK device.mk launcher")
else:
    print("JA launcher")
