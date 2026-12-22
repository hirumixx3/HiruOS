# HiruOS — repos estilo org

Devs: Hirumisu (principal) e M. Base Evolution X/LineageOS 17, r8q, kernel 4.19 + KernelSU.

| Projeto na tree | Repo HiruOS | Patch |
|---|---|---|
| `build/make` | [hirumixx3/android_build_make](https://github.com/hirumixx3/android_build_make) | `patches/build__make.patch` |
| `device/samsung/r8q` | [hirumixx3/android_device_samsung_r8q](https://github.com/hirumixx3/android_device_samsung_r8q) | `patches/device__samsung__r8q.patch` |
| `frameworks/base` | [hirumixx3/android_frameworks_base](https://github.com/hirumixx3/android_frameworks_base) | `patches/frameworks__base.patch` |
| `hardware/libhardware` | [hirumixx3/android_hardware_libhardware](https://github.com/hirumixx3/android_hardware_libhardware) | `patches/hardware__libhardware.patch` |
| `kernel/samsung/sm8250` | [hirumixx3/android_kernel_samsung_sm8250](https://github.com/hirumixx3/android_kernel_samsung_sm8250) | `patches/kernel__samsung__sm8250.patch` |
| `lineage-sdk` | [hirumixx3/android_lineage-sdk](https://github.com/hirumixx3/android_lineage-sdk) | `patches/lineage-sdk.patch` |
| `packages/apps/Aperture` | [hirumixx3/android_packages_apps_Aperture](https://github.com/hirumixx3/android_packages_apps_Aperture) | `patches/packages__apps__Aperture.patch` |
| `packages/apps/Contacts` | [hirumixx3/android_packages_apps_Contacts](https://github.com/hirumixx3/android_packages_apps_Contacts) | `patches/packages__apps__Contacts.patch` |
| `packages/apps/DeskClock` | [hirumixx3/android_packages_apps_DeskClock](https://github.com/hirumixx3/android_packages_apps_DeskClock) | `patches/packages__apps__DeskClock.patch` |
| `packages/apps/Dialer` | [hirumixx3/android_packages_apps_Dialer](https://github.com/hirumixx3/android_packages_apps_Dialer) | `patches/packages__apps__Dialer.patch` |
| `packages/apps/DocumentsUI` | [hirumixx3/android_packages_apps_DocumentsUI](https://github.com/hirumixx3/android_packages_apps_DocumentsUI) | `patches/packages__apps__DocumentsUI.patch` |
| `packages/apps/Etar` | [hirumixx3/android_packages_apps_Etar](https://github.com/hirumixx3/android_packages_apps_Etar) | `patches/packages__apps__Etar.patch` |
| `packages/apps/Evolver` | [hirumixx3/android_packages_apps_Evolver](https://github.com/hirumixx3/android_packages_apps_Evolver) | `patches/packages__apps__Evolver.patch` |
| `packages/apps/ExactCalculator` | [hirumixx3/android_packages_apps_ExactCalculator](https://github.com/hirumixx3/android_packages_apps_ExactCalculator) | `patches/packages__apps__ExactCalculator.patch` |
| `packages/apps/Gallery2` | [hirumixx3/android_packages_apps_Gallery2](https://github.com/hirumixx3/android_packages_apps_Gallery2) | `patches/packages__apps__Gallery2.patch` |
| `packages/apps/GameSpace` | [hirumixx3/android_packages_apps_GameSpace](https://github.com/hirumixx3/android_packages_apps_GameSpace) | `patches/packages__apps__GameSpace.patch` |
| `packages/apps/Glimpse` | [hirumixx3/android_packages_apps_Glimpse](https://github.com/hirumixx3/android_packages_apps_Glimpse) | `patches/packages__apps__Glimpse.patch` |
| `packages/apps/Jelly` | [hirumixx3/android_packages_apps_Jelly](https://github.com/hirumixx3/android_packages_apps_Jelly) | `patches/packages__apps__Jelly.patch` |
| `packages/apps/Launcher3` | [hirumixx3/android_packages_apps_Launcher3](https://github.com/hirumixx3/android_packages_apps_Launcher3) | `patches/packages__apps__Launcher3.patch` |
| `packages/apps/Messaging` | [hirumixx3/android_packages_apps_Messaging](https://github.com/hirumixx3/android_packages_apps_Messaging) | `patches/packages__apps__Messaging.patch` |
| `packages/apps/Recorder` | [hirumixx3/android_packages_apps_Recorder](https://github.com/hirumixx3/android_packages_apps_Recorder) | `patches/packages__apps__Recorder.patch` |
| `packages/apps/Settings` | [hirumixx3/android_packages_apps_Settings](https://github.com/hirumixx3/android_packages_apps_Settings) | `patches/packages__apps__Settings.patch` |
| `packages/apps/ThemeStore` | [hirumixx3/android_packages_apps_ThemeStore](https://github.com/hirumixx3/android_packages_apps_ThemeStore) | `patches/packages__apps__ThemeStore.patch` |
| `packages/apps/Updater` | [hirumixx3/android_packages_apps_Updater](https://github.com/hirumixx3/android_packages_apps_Updater) | `patches/packages__apps__Updater.patch` |
| `vendor/extras` | [hirumixx3/android_vendor_extras](https://github.com/hirumixx3/android_vendor_extras) | `patches/vendor__extras.patch` |
| `vendor/gms` | [hirumixx3/android_vendor_gms](https://github.com/hirumixx3/android_vendor_gms) | `patches/vendor__gms.patch` |
| `vendor/lineage` | [hirumixx3/android_vendor_lineage](https://github.com/hirumixx3/android_vendor_lineage) | `patches/vendor__lineage.patch` |
| `vendor/pixel-style` | [hirumixx3/android_vendor_pixel-style](https://github.com/hirumixx3/android_vendor_pixel-style) | `patches/vendor__pixel-style.patch` |

Estado: repos separados ainda nao criados — a integracao GitHub retorna
403 ao criar/forkar repo. Criar os repos acima na conta e pushar cada patch
como commit sobre a base pinada em manifest/snapshot-revisions.txt; depois
descomentar manifest/local_manifests/hiruos-repos.xml.

Manifest principal: https://github.com/hirumixx3/HiruOS
