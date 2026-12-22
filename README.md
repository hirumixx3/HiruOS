# HiruOS

ROM Android personalizada do **Hirumisu** (dev principal) e **M**, baseada em
Android / LineageOS / Evolution X 17 (`lineage-24.0`), feita para o
**Galaxy S20 FE (r8q)**, kernel downstream 4.19 + KernelSU.

> `about_info`: "HiruOS é uma ROM Android personalizada do Hirumisu, baseada
> em Android e no projeto LineageOS, feita para o Galaxy S20 FE (r8q)."

Este repositório é o **snapshot de source da HiruOS 1.6** tirado da tree de
build (`~/evox_r8q`) em **2026-12-22T01:02:13Z**, com a build da 1.6 (snapshot somente-leitura, sem interromper a build; ver
[`docs/SNAPSHOT-STATE.txt`](docs/SNAPSHOT-STATE.txt)). A source da ROM é a
tree Android completa (1264 projetos via `repo`); o que é específico da
HiruOS são o manifest local do r8q + as alterações em 28 projetos, que estão
aqui como patches aplicáveis sobre a base Evolution X/LineageOS.

## O que tem aqui

| Pasta | Conteúdo |
|---|---|
| `manifest/` | `default.xml` + `snippets/` do manifest Evolution X (repo `Evolution-X/manifest` @ `201768fd6815932e6cbbf401733359b3c0291e47`), `local_manifests/r8q.xml` (device/kernel/vendor downstream do r8q) e `snapshot-revisions.txt` com o HEAD exato dos 1264 projetos no snapshot |
| `patches/` | Um patch por projeto alterado (28 projetos), gerado com `git diff HEAD` + arquivos novos de texto. Nome = caminho do projeto com `__` no lugar de `/`. Inclui SystemUI/central iOS (`frameworks__base.patch`, com `IosControlCenter.kt` novo), Evolver, Settings, device r8q, kernel, vendor/lineage, vendor/gms, Launcher3, ícones dos apps etc. Lista em [`docs/DIRTY-PROJECTS.txt`](docs/DIRTY-PROJECTS.txt) |
| `patches-extra/` | Patches históricos guardados na home/`uploads` do servidor (era mainline/launcher Google/Cast e o split da central). **Não** fazem parte da 1.5 — referência apenas |
| `scripts/` | Scripts de build e de aplicação usados de verdade (`home/hiruos15_build.sh` é o da build 1.5), scripts das versões 1.2/1.3, gerador de ícones e `apply-patches.sh` |
| `docs/` | Estado do snapshot, projetos alterados, KernelSU e a lista do que foi excluído de propósito |

## O que NÃO está aqui (de propósito)

Ver [`docs/EXCLUDED-BINARIES.txt`](docs/EXCLUDED-BINARIES.txt) — caminho,
tamanho e MD5 de cada item:

- **Chaves privadas de assinatura** (`build/make/target/product/security/*.pk8`
  + certificados): nunca sobem. A única alteração em `build/make` são as
  chaves; gere/coloque as suas antes de buildar (ver abaixo).
- **Binários proprietários grandes**: APKs Google adicionados em `vendor/gms`
  (YouTube, Books, Drive, Docs, Sheets, Slides, Meet, Play Games, Gmail,
  YouTube Music, Keep — os `Android.mk` deles estão no patch), o
  `Launcher3QuickStep.apk` pré-compilado em `device/samsung/r8q/launcher/`
  (o `Android.bp` está no patch; a source do launcher é o projeto
  `packages/apps/Launcher3`) e os blobs de vendor (vêm do manifest, TheMuppets).
- **Assets binários**: ícones PNG `drawable-xxxhdpi` dos apps, bootanimations
  (`vendor/lineage/bootanimation/prebuilts/*.zip`), wallpaper padrão e os PNGs
  de mipmap do Etar. Os scripts que geram os ícones estão em
  `scripts/icons/` + `scripts/home/apply_icons.py`; o da bootanimation em
  `scripts/hiru13/genboot.py`. Sem esses assets a ROM compila, mas com
  ícones/bootanimation da base.
- **KernelSU**: é um repo aninhado limpo, não foi dumpado — clone
  `https://github.com/doubledashdot/sKernelSU` @
  `714d4be749b83fd90cc7a2fcca8f95d7474083fc` em
  `kernel/samsung/sm8250/KernelSU` e crie o symlink
  `kernel/samsung/sm8250/drivers/kernelsu -> ../KernelSU/kernel`
  (ver [`docs/KERNELSU.txt`](docs/KERNELSU.txt)).
- `out/`, logs de build e backups `.bak14` da SystemUI.

## Reproduzir a build

Pré-requisitos: máquina Linux com as dependências de build do LineageOS/
Evolution X, `repo`, espaço (~300 GB+) e ccache (opcional, recomendado).

```bash
# 1. Sincronizar a base Evolution X 17 (lineage-24.0)
mkdir -p ~/evox_r8q && cd ~/evox_r8q
repo init -u https://github.com/Evolution-X/manifest.git -b lineage-24.0
#    (manifest/ neste repo é a cópia exata usada no snapshot;
#     manifest/snapshot-revisions.txt fixa o HEAD de cada projeto)

# 2. Manifest local do r8q (device/kernel/vendor downstream 4.19)
mkdir -p .repo/local_manifests
cp /caminho/para/HiruOS/manifest/local_manifests/r8q.xml .repo/local_manifests/
repo sync -c -j8 --no-clone-bundle --no-tags

# 3. KernelSU (repo aninhado + symlink)
git clone https://github.com/doubledashdot/sKernelSU kernel/samsung/sm8250/KernelSU
git -C kernel/samsung/sm8250/KernelSU checkout 714d4be749b83fd90cc7a2fcca8f95d7474083fc
ln -s ../KernelSU/kernel kernel/samsung/sm8250/drivers/kernelsu

# 4. Aplicar as alterações da HiruOS
/caminho/para/HiruOS/scripts/apply-patches.sh ~/evox_r8q /caminho/para/HiruOS/patches

# 5. Chaves de assinatura: coloque as SUAS em
#    build/make/target/product/security/ (platform, testkey, media, shared,
#    networkstack, bluetooth, nfc, sdk_sandbox, releasekey — .pk8 + .x509.pem)
#    ou gere com development/tools/make_key. Sem isso, usa as chaves de teste
#    da base.

# 6. Assets binários (ícones/bootanimation/APKs Google): regenere com os
#    scripts em scripts/icons/ e scripts/hiru13/genboot.py, ou copie de uma
#    build anterior conferindo os MD5 em docs/EXCLUDED-BINARIES.txt.

# 7. Build (mesmo comando da build 1.5)
export USE_CCACHE=1 CCACHE_DIR=~/ccache CCACHE_EXEC=/usr/bin/ccache
source build/envsetup.sh
lunch lineage_r8q-cp2a-user
export BUILD_USERNAME=hirumisu_pro_dev BUILD_HOSTNAME=hiruos
m evolution -j8
# zip em out/target/product/r8q/HiruOS-17.0-<data>-r8q-1.5-Unofficial.zip
```

## Estado do snapshot

- Base: Evolution X 17 / `lineage-24.0`, manifest @ `201768f`, 1264 projetos,
  28 com alterações locais (todas em `patches/`).
- Versão na tree: **HiruOS 1.5** (`vendor/lineage/config/version.mk`).
- Snapshot tirado com a build da 1.5 rodando (ninja `evolution`, etapa
  `ota_from_target_files`), sem interromper; re-checagem logo depois mostrou
  **nenhuma mudança de source** em relação ao snapshot. Se a build/agente em
  paralelo editar a tree depois de 2026-12-22T01:02:13Z, isso não está aqui.
- Nada aqui foi testado em aparelho por este snapshot — é só a source.

## Repos estilo org

Ver [`docs/ORG-REPOS.md`](docs/ORG-REPOS.md) e `manifest/local_manifests/hiruos-repos.xml`.
