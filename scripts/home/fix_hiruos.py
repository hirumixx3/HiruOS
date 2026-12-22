import pathlib
root=pathlib.Path.home()/"evox_r8q"
def edit(p,pairs):
    f=root/p; s=f.read_text()
    for a,b in pairs:
        assert a in s,(p,a[:70]); s=s.replace(a,b,1)
    f.write_text(s); print("OK",p)
edit("vendor/lineage/config/version.mk",[
 ("-$(LINEAGE_BUILD)-1.0-","-$(LINEAGE_BUILD)-1.1-"),
 ("LINEAGE_DISPLAY_VERSION := v1.0-","LINEAGE_DISPLAY_VERSION := v1.1-"),
 ("ro.modversion=1.0","ro.modversion=1.1")])
# device overlay nav
cfg=root/"device/samsung/r8q/overlay/frameworks/base/core/res/res/values/config.xml"
s=cfg.read_text()
if "config_navBarInteractionMode" not in s:
    s=s.replace("</resources>",'    <integer name="config_navBarInteractionMode">0</integer>\n    <string name="config_recentsComponentName" translatable="false">com.android.launcher3/com.android.quickstep.RecentsActivity</string>\n</resources>')
    cfg.write_text(s); print("OK device overlay config")
dim=root/"device/samsung/r8q/overlay/frameworks/base/core/res/res/values/dimens.xml"
s=dim.read_text()
if "navigation_bar_height" not in s:
    s=s.replace("</resources>",'    <dimen name="navigation_bar_height">48dp</dimen>\n    <dimen name="navigation_bar_height_landscape">48dp</dimen>\n    <dimen name="navigation_bar_frame_height">@dimen/navigation_bar_height</dimen>\n</resources>')
    dim.write_text(s); print("OK device overlay dimens")

# launcher prebuilt + whitelist no device.mk downstream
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
