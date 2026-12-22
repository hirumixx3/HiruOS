import os, re, glob
R=os.path.expanduser('~/evox_r8q')
def read(p): return open(os.path.join(R,p)).read()
def write(p,s): open(os.path.join(R,p),'w').write(s); print('wrote',p)
def sub(p,a,b):
    s=read(p); assert a in s, (p,a[:80]); write(p,s.replace(a,b,1))

# A navbar: launcher3 variants (Trebuchet is default; NexusLauncher not installed)
p='vendor/extras/evolution.mk'; s=read(p)
old="""ifeq ($(WITH_GMS),true)
PRODUCT_PACKAGES += \\
    NavbarAndroidPixelLauncherOverlay \\
    NavbarAsusPixelLauncherOverlay \\
    NavbarDoraPixelLauncherOverlay \\
    NavbarMotoPixelLauncherOverlay \\
    NavbarNexusPixelLauncherOverlay \\
    NavbarOldPixelLauncherOverlay \\
    NavbarOnePlusPixelLauncherOverlay \\
    NavbarOneUiPixelLauncherOverlay \\
    NavbarSammyPixelLauncherOverlay \\
    NavbarTecnoCamonPixelLauncherOverlay
else"""
new="""# HiruOS: launcher padrao e o Trebuchet (com.android.launcher3); NexusLauncher
# nao vai na ROM, entao os overlays tem que mirar launcher3 senao o seletor
# so mostra Default. Mesmo package name das variantes Pixel: nao instalar as duas.
ifeq ($(WITH_GMS),true)
PRODUCT_PACKAGES += \\
    NavbarAndroidOverlay \\
    NavbarAsusOverlay \\
    NavbarDoraOverlay \\
    NavbarEvolutionOverlay \\
    NavbarMotoOverlay \\
    NavbarNexusOverlay \\
    NavbarOldOverlay \\
    NavbarOnePlusOverlay \\
    NavbarOneUiOverlay \\
    NavbarSammyOverlay \\
    NavbarTecnoCamonOverlay
else"""
assert old in s; s=s.replace(old,new)
# also add Evolution to else branch if missing
if 'NavbarEvolutionOverlay \\\n    NavbarMotoOverlay' not in s.split('else')[1].split('endif')[0]:
    pass
# B signal/wifi overlays all
names=[]
for d in sorted(glob.glob(os.path.join(R,'vendor/extras/themes/icons/signal/*'))+glob.glob(os.path.join(R,'vendor/extras/themes/icons/wifi/*'))):
    bp=open(os.path.join(d,'Android.bp')).read()
    m=re.search(r'name:\s*"([^"]+)"',bp); names.append(m.group(1))
print('signal/wifi overlays',len(names))
if 'IosSignalOverlay' not in s:
    block='\n# HiruOS: estilos de icone da barra de status (sinal e Wi-Fi separados)\nPRODUCT_PACKAGES += \\\n    '+' \\\n    '.join(names)+'\n'
    s=s.replace('# Themes\nPRODUCT_PACKAGES += \\', block+'\n# Themes\nPRODUCT_PACKAGES += \\',1)
write(p,s)

# C generalize NavigationBarIcons
p='packages/apps/Evolver/src/org/evolution/settings/fragments/themes/NavigationBarIcons.java'; s=read(p)
s=s.replace('    private String mCategory = "android.theme.customization.navbar";',
'''    protected String category() { return "android.theme.customization.navbar"; }
    protected String targetPackage() {
        return Utils.isPackageInstalled(getContext(), "com.google.android.apps.nexuslauncher", false)
                ? "com.google.android.apps.nexuslauncher" : "com.android.launcher3";
    }
    protected String[] previewDrawables() {
        return new String[] {"ic_sysbar_back", "ic_sysbar_home", "ic_sysbar_recent"};
    }
    protected int titleRes() { return R.string.themes_navigation_bar_icons_title; }
    private String mCategory;''')
s=s.replace('        getActivity().setTitle(R.string.themes_navigation_bar_icons_title);',
              '        getActivity().setTitle(titleRes());\n        mCategory = category();')
s=s.replace('''        mLauncherPackage = Utils.isPackageInstalled(getContext(), "com.google.android.apps.nexuslauncher", false)
                ? "com.google.android.apps.nexuslauncher"
                : "com.android.launcher3";''',
              '        mLauncherPackage = targetPackage();')
s=s.replace('''                return new Preview(
                        getDrawable(context, navPkg, "ic_sysbar_back"),
                        getDrawable(context, navPkg, "ic_sysbar_home"),
                        getDrawable(context, navPkg, "ic_sysbar_recent"),''',
'''                String[] d = previewDrawables();
                return new Preview(
                        getDrawable(context, navPkg, d[0]),
                        getDrawable(context, navPkg, d[1]),
                        getDrawable(context, navPkg, d[2]),''')
# default preview: for android target use settings res fallback already; guard resId 0
s=s.replace('            int resId = res.getIdentifier(drawableName, "drawable", pkg);\n            return res.getDrawable(resId);',
              '            int resId = res.getIdentifier(drawableName, "drawable", pkg);\n            return resId == 0 ? null : res.getDrawable(resId);')
write(p,s)

# subclasses
base='packages/apps/Evolver/src/org/evolution/settings/fragments/themes/'
write(base+'SignalIconStyle.java','''package org.evolution.settings.fragments.themes;

import com.android.settings.R;

/** HiruOS: estilo do icone de sinal da barra de status, separado do Wi-Fi. */
public class SignalIconStyle extends NavigationBarIcons {
    @Override protected String category() { return "android.theme.customization.signal_icon"; }
    @Override protected String targetPackage() { return "android"; }
    @Override protected String[] previewDrawables() {
        return new String[] {"ic_signal_cellular_2_4_bar", "ic_signal_cellular_3_4_bar",
                "ic_signal_cellular_4_4_bar"};
    }
    @Override protected int titleRes() { return R.string.theme_customization_signal_icon_title; }
}
''')
write(base+'WifiIconStyle.java','''package org.evolution.settings.fragments.themes;

import com.android.settings.R;

/** HiruOS: estilo do icone de Wi-Fi da barra de status, separado do sinal. */
public class WifiIconStyle extends NavigationBarIcons {
    @Override protected String category() { return "android.theme.customization.wifi_icon"; }
    @Override protected String targetPackage() { return "android"; }
    @Override protected String[] previewDrawables() {
        return new String[] {"ic_wifi_signal_2", "ic_wifi_signal_3", "ic_wifi_signal_4"};
    }
    @Override protected int titleRes() { return R.string.theme_customization_wifi_icon_title; }
}
''')

# D themes xml entries after navbar
p='packages/apps/Evolver/res/xml/evolution_settings_themes.xml'; s=read(p)
if 'SignalIconStyle' not in s:
    anchor='            android:fragment="org.evolution.settings.fragments.themes.NavigationBarIcons"/>'
    add=anchor+'''

        <!-- Status bar signal icon style (separate from Wi-Fi) -->
        <Preference
            android:key="android.theme.customization.signal_icon"
            android:title="@string/theme_customization_signal_icon_title"
            android:summary="@string/theme_customization_signal_icon_summary"
            android:fragment="org.evolution.settings.fragments.themes.SignalIconStyle"/>

        <!-- Status bar Wi-Fi icon style (separate from signal) -->
        <Preference
            android:key="android.theme.customization.wifi_icon"
            android:title="@string/theme_customization_wifi_icon_title"
            android:summary="@string/theme_customization_wifi_icon_summary"
            android:fragment="org.evolution.settings.fragments.themes.WifiIconStyle"/>'''
    assert anchor in s; s=s.replace(anchor,add,1); write(p,s)

# E default icon shape Samsung via framework overlay in device overlay
# find device overlay frameworks config
cands=glob.glob(os.path.join(R,'device/samsung/r8q/overlay/frameworks/base/core/res/res/values/*.xml'))
print('device fw overlay',cands)
mask=re.search(r'<string name="config_icon_mask"[^>]*>(.*?)</string>',
    read('vendor/extras/themes/iconshapes/IconShapeSamsungOverlay/res/values/config.xml'),re.S).group(1)
for c in cands:
    t=open(c).read()
    if 'config_icon_mask' in t: print('mask already',c); break
else:
    if cands:
        c=cands[0]; t=open(c).read()
        t=t.replace('</resources>','    <!-- HiruOS: formato de icone Samsung (squircle) como padrao -->\n    <string name="config_icon_mask" translatable="false">'+mask+'</string>\n</resources>')
        open(c,'w').write(t); print('mask added',c)

# F migration defaults in QsPanelStyleRepository: OneUI navbar + Samsung icon shape once
p='frameworks/base/packages/SystemUI/src/com/android/systemui/qs/panels/data/repository/QsPanelStyleRepository.kt'; s=read(p)
if 'hiruos_overlay_migrated_v13' not in s:
    s=s.replace('import android.content.Context','import android.content.Context\nimport android.content.om.OverlayManager\nimport android.os.UserHandle',1) if 'import android.content.om.OverlayManager' not in s else s
    # UserHandle already imported
    s=s.replace('import android.os.UserHandle\nimport android.os.UserHandle','import android.os.UserHandle')
    anchor='''                Settings.System.putInt(resolver, "hiruos_qs_migrated_v13", 1)
            }'''
    add=anchor+'''
            // HiruOS 1.3: padrao OneUI na barra de navegacao e formato Samsung
            // nos icones, uma vez so (depois vale a escolha no seletor).
            if (Settings.System.getInt(resolver, "hiruos_overlay_migrated_v13", 0) != 1) {
                val om = context.getSystemService(OverlayManager::class.java)
                try {
                    om?.setEnabledExclusiveInCategory(
                        "com.android.system.navbar.oneui", UserHandle.SYSTEM)
                } catch (e: Exception) {
                }
                try {
                    om?.setEnabledExclusiveInCategory(
                        "com.android.theme.icon.samsung", UserHandle.SYSTEM)
                } catch (e: Exception) {
                }
                Settings.System.putInt(resolver, "hiruos_overlay_migrated_v13", 1)
            }'''
    assert anchor in s; s=s.replace(anchor,add,1); write(p,s)
print('done')
