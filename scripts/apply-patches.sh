#!/bin/bash
# Aplica os patches da HiruOS sobre uma tree Evolution X/LineageOS sincronizada.
# Uso: apply-patches.sh <tree_root> <patches_dir>
# Ex.: apply-patches.sh ~/evox_r8q ~/HiruOS/patches
set -u
TREE="${1:?uso: apply-patches.sh <tree_root> <patches_dir>}"
PATCHES="${2:?uso: apply-patches.sh <tree_root> <patches_dir>}"
fail=0
for patch in "$PATCHES"/*.patch; do
    name="$(basename "$patch" .patch)"
    project="$(echo "$name" | sed 's/__/\//g')"
    dir="$TREE/$project"
    if [ ! -d "$dir" ]; then
        echo "SKIP  $project (projeto nao existe na tree)"
        continue
    fi
    if ! grep -q '^diff --git ' "$patch"; then
        echo "SKIP  $project (patch vazio - so chaves de assinatura, ver README)"
        continue
    fi
    if git -C "$dir" apply --check "$patch" 2>/dev/null; then
        git -C "$dir" apply "$patch" && echo "OK    $project"
    else
        echo "FAIL  $project (git apply --check falhou; confira o HEAD base no cabecalho do patch)"
        fail=1
    fi
done
echo
echo "Lembretes pos-patch (ver README.md e docs/EXCLUDED-BINARIES.txt):"
echo " - KernelSU: clone doubledashdot/sKernelSU @ 714d4be7 em kernel/samsung/sm8250/KernelSU"
echo "   + symlink kernel/samsung/sm8250/drivers/kernelsu -> ../KernelSU/kernel"
echo " - Chaves de assinatura proprias em build/make/target/product/security/"
echo " - Assets binarios (icones/bootanimation/APKs Google) nao estao nos patches"
exit $fail
