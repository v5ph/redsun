# Source this (do not execute) when working on redsun:  source redsun-env.sh
# Kept out of .zshrc so the SDK's gcc does not shadow the system one elsewhere.

export MESASDK_ROOT=/Applications/mesasdk
source "$MESASDK_ROOT/bin/mesasdk_init.sh"

# On macOS 27, any SDKROOT breaks the SDK's C compiles ("unknown type name 'FILE'").
# Leave it unset so the SDK's bundled sysroot is used.
unset SDKROOT

export MESA_DIR="$HOME/mesa/mesa-26.04.1"
export OMP_NUM_THREADS=8
