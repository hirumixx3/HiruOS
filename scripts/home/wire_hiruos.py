import pathlib
root=pathlib.Path.home()/"evox_r8q"
def edit(p, pairs):
    f=root/p; s=f.read_text()
    for a,b in pairs:
        assert a in s, (p,a[:80])
        s=s.replace(a,b,1)
    f.write_text(s); print("OK",p)

edit("frameworks/base/packages/SystemUI/src/com/android/systemui/qs/panels/shared/model/QsPanelStyle.kt",[
 ("    ONEUI(7);","    ONEUI(7),\n\n    /** The iOS-style Control Center, HiruOS default. */\n    IOS(8);")])

edit("frameworks/base/packages/SystemUI/src/com/android/systemui/qs/panels/data/repository/QsPanelStyleRepository.kt",[
 ("systemSettings\n            .intSetting(Settings.System.QS_PANEL_STYLE, 0)",
  "systemSettings\n            .intSetting(Settings.System.QS_PANEL_STYLE, QsPanelStyle.IOS.value)"),
 ("QsPanelStyle.of(readInt(Settings.System.QS_PANEL_STYLE, 0))",
  "QsPanelStyle.of(readInt(Settings.System.QS_PANEL_STYLE, QsPanelStyle.IOS.value))")])

qs="frameworks/base/packages/SystemUI/src/com/android/systemui/qs/composefragment/QSFragmentCompose.kt"
s=(root/qs).read_text()
anchor="                            } else if (LocalQsPanelStyle.current == QsPanelStyle.ONEUI) {"
assert anchor in s
branch='''                            } else if (LocalQsPanelStyle.current == QsPanelStyle.IOS) {
                                val largeTiles by
                                    viewModel.quickQuickSettingsViewModel.iconTilesViewModel
                                        .largeTiles
                                        .collectAsStateWithLifecycle()
                                Column {
                                    IosControlCenterPanel(
                                        tiles = containerViewModel.tileGridViewModel.tileViewModels,
                                        largeTileSpecs = largeTiles.map { it.spec }.toSet(),
                                        brightness = {
                                            Element(
                                                Elements.BrightnessSlider,
                                                modifier = Modifier.fillMaxSize(),
                                            ) {
                                                OneUiBrightnessSlider(
                                                    containerViewModel.brightnessSliderViewModel,
                                                    Modifier.fillMaxSize(),
                                                )
                                            }
                                        },
                                        mediaViewModelFactory = viewModel.mediaViewModelFactory,
                                        mediaBehavior = viewModel.qsMediaUiBehavior,
                                        showMedia = viewModel.qsMediaVisible,
                                        interactive = viewModel.isQsVisibleAndAnyShadeExpanded,
                                    )
                                    if (!topEditButton) StyledPanelEditButton()
                                }
'''
s=s.replace(anchor, branch+anchor,1)
(root/qs).write_text(s); print("OK",qs)

edit("packages/apps/Evolver/res/values/evolution_arrays.xml",[
 ("        <item>@string/qs_panel_style_oneui</item>\n    </string-array>",
  "        <item>@string/qs_panel_style_oneui</item>\n        <item>@string/qs_panel_style_ios</item>\n    </string-array>"),
 ("        <item>7</item>\n    </string-array>",
  "        <item>7</item>\n        <item>8</item>\n    </string-array>")])

# string for ios style next to oneui string
f=root/"packages/apps/Evolver/res/values/evolution_strings.xml"; s=f.read_text()
import re
m=re.search(r'.*name="qs_panel_style_oneui".*\n',s); assert m
s=s.replace(m.group(0), m.group(0)+'    <string name="qs_panel_style_ios" translatable="false">iOS Control Center (HiruOS)</string>\n',1)
f.write_text(s); print("OK strings")

for p in ["packages/apps/Evolver/src/org/evolution/settings/fragments/quicksettings/QsPanelStyleSettings.java",
          "packages/apps/Evolver/src/org/evolution/settings/fragments/quicksettings/QuickSettings.java"]:
    f=root/p; s=f.read_text()
    s2=s.replace("Settings.System.QS_PANEL_STYLE, 0,","Settings.System.QS_PANEL_STYLE, 8,")
    f.write_text(s2); print("OK",p, s!=s2)
