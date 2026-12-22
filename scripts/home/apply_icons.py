import pathlib, shutil
root=pathlib.Path.home()/"evox_r8q"
icons=pathlib.Path.home()/"hiruos_icons_v2"
# asset, resdir, launcher xml rel, drawable prefix
MAP=[
 ("settings","packages/apps/Settings/res","mipmap/ic_launcher_settings.xml","ic_launcher_settings"),
 ("camera","packages/apps/Aperture/app/src/main/res","mipmap-anydpi/ic_launcher.xml","ic_launcher"),
 ("gallery","packages/apps/Gallery2/res","mipmap-anydpi/ic_launcher.xml","ic_launcher"),
 ("browser","packages/apps/Jelly/app/src/main/res","mipmap-anydpi/ic_launcher.xml","ic_launcher"),
 ("calendar","packages/apps/Etar/app/src/main/res","mipmap-anydpi-v26/ic_launcher.xml","ic_launcher"),
 ("clock","packages/apps/DeskClock/res","mipmap-anydpi/ic_launcher.xml","ic_launcher"),
 ("calculator","packages/apps/ExactCalculator/res","mipmap-anydpi/ic_launcher.xml","ic_launcher"),
 ("files","packages/apps/DocumentsUI/res","mipmap-anydpi/ic_launcher.xml","ic_launcher"),
 ("evolver","packages/apps/Evolver/res","mipmap-anydpi-v26/ic_launcher_evolver.xml","ic_launcher_evolver"),
 ("themestore","packages/apps/ThemeStore/res","mipmap-anydpi-v26/ic_launcher.xml","ic_launcher"),
 ("updater","packages/apps/Updater/app/src/main/res","mipmap-anydpi/ic_launcher.xml","ic_launcher"),
 ("gamespace","packages/apps/GameSpace/app/src/main/res","mipmap-anydpi/ic_launcher.xml","ic_launcher"),
 ("phone","packages/apps/Dialer/java/com/android/dialer/app/res","mipmap-anydpi/ic_launcher.xml","ic_launcher"),
 ("contacts","packages/apps/Contacts/res","mipmap-anydpi/ic_launcher.xml","ic_launcher"),
 ("messages","packages/apps/Messaging/res","mipmap-anydpi/ic_launcher.xml","ic_launcher"),
]
for asset,res,xml,prefix in MAP:
    resdir=root/res
    if not resdir.is_dir():
        print("SKIP sem res",asset,res); continue
    d=resdir/"drawable-xxxhdpi"; d.mkdir(parents=True,exist_ok=True)
    for kind in ("foreground","background","monochrome"):
        src=icons/f"{asset}_{kind}.png"
        if src.exists():
            shutil.copy(src,d/f"{prefix}_{kind}.png")
    # remove vetores conflitantes com mesmo nome
    for kind in ("foreground","background","monochrome"):
        v=resdir/"drawable"/f"{prefix}_{kind}.xml"
        if v.exists(): v.unlink(); print("rm vetor",v.relative_to(root))
    x=resdir/xml; x.parent.mkdir(parents=True,exist_ok=True)
    x.write_text(f'''<?xml version="1.0" encoding="utf-8"?>
<adaptive-icon xmlns:android="http://schemas.android.com/apk/res/android">
    <background android:drawable="@drawable/{prefix}_background" />
    <foreground android:drawable="@drawable/{prefix}_foreground" />
    <monochrome android:drawable="@drawable/{prefix}_monochrome" />
</adaptive-icon>
''')
    print("OK",asset,xml)
# Gallery2 camera icon
g=root/"packages/apps/Gallery2/res"
for kind in ("foreground","background","monochrome"):
    src=icons/f"camera_{kind}.png"
    if src.exists(): shutil.copy(src,g/"drawable-xxxhdpi"/f"ic_launcher_camera_{kind}.png")
print("OK gallery camera")
# Settings themed icon aponta pro monochrome novo
s=root/"packages/apps/Settings/res/drawable-xxxhdpi"
if (icons/"settings_monochrome.png").exists():
    shutil.copy(icons/"settings_monochrome.png",s/"themed_icon_settings.png")
print("OK settings themed")
