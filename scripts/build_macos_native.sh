#!/usr/bin/env bash
# Native Apple-silicon builds for the engines that are compiled from source.
#
#   build_macos_native.sh <caissa|clover|ethereal|patricia> <out-dir>
#
# Runs on a macOS arm64 machine (the macos-15 CI runner) with the Xcode command
# line tools. It replaces the Docker cross-builds in Dockerfile.macos-silicon,
# whose base image (ghcr.io/shepherdjerred/macos-cross-compiler) is no longer
# available. The recipes are the same ones, with the system clang.
# Written for the bash 3.2 that ships with macOS.
set -euo pipefail

ENGINE="$1"
OUT="$(mkdir -p "$2" && cd "$2" && pwd)"
[ "$(uname -s)" = Darwin ] || { echo "build_macos_native.sh must run on macOS" >&2; exit 2; }

JOBS="$(sysctl -n hw.ncpu)"
SRC="$(mktemp -d)"
trap 'rm -rf "$SRC"' EXIT

clone() { # <repo> <ref>
  git clone --depth 1 --branch "$2" "$1" "$SRC/src" 2>/dev/null || {
    rm -rf "$SRC/src"
    git clone "$1" "$SRC/src"
    git -C "$SRC/src" checkout --force "$2"
  }
  git -C "$SRC/src" rev-parse HEAD
}

strip_march() { perl -pi -e 's/-march=\S+//g' "$1"; }

case "$ENGINE" in
  ethereal)
    clone "${ETH_REPO:-https://github.com/AndyGrant/Ethereal}" "${ETH_REF:-master}" > "$OUT/ETHEREAL_COMMIT.txt"
    cd "$SRC/src/src"
    strip_march makefile
    # macOS gives threads other than the main one a 512 KB stack (Linux: 8 MB),
    # which Ethereal's search overflows within a few plies. Create its search
    # threads with a 16 MB stack.
    perl -0pi -e 's/#include <pthread.h>/#include <pthread.h>\nstatic pthread_attr_t *eth_big_stack(void) { static pthread_attr_t a; static int ready = 0; if (!ready) { pthread_attr_init(&a); pthread_attr_setstacksize(&a, 16 * 1024 * 1024); ready = 1; } return &a; }/; s/pthread_create\(([^,]+), NULL,/pthread_create($1, eth_big_stack(),/g' search.c uci.c
    grep -c 'eth_big_stack()' search.c uci.c
    make -B -j"$JOBS" basic CC=clang EXE=Ethereal
    cp ./Ethereal "$OUT/ethereal"
    ;;
  patricia)
    clone "${PAT_REPO:-https://github.com/Adam-Kulju/Patricia}" "${PAT_REF:-5.1}" > "$OUT/PATRICIA_COMMIT.txt"
    cd "$SRC/src/engine"
    strip_march Makefile
    make -B -j"$JOBS" CXX=clang++ CC=clang
    cp ./patricia "$OUT/patricia"
    ;;
  clover)
    clone "${CLOVER_REPO:-https://github.com/lucametehau/CloverEngine}" "${CLOVER_REF:-master}" > "$OUT/CLOVER_COMMIT.txt"
    cd "$SRC/src/src"
    perl -pi -e 's/-flto-partition=one//g' makefile
    strip_march makefile
    perl -pi -e 's/board\.checkers\(\) != 0(?!U)/board.checkers() != 0ULL/g' search.h
    make -B build_flag=old CC=clang CXX=clang++
    pick="$(ls -1 Clover*old* clover*old* 2>/dev/null | head -n1 || true)"
    [ -n "$pick" ] || pick="$(ls -1t Clover* clover* 2>/dev/null | head -n1 || true)"
    [ -n "$pick" ] && [ -f "$pick" ] || { echo "No Clover binary found" >&2; ls -la; exit 2; }
    cp "$pick" "$OUT/clover"
    net="$(ls -1 "$SRC"/src/src/*.nnue "$SRC"/src/*.nnue 2>/dev/null | head -n1 || true)"
    [ -n "$net" ] || { echo "No Clover network found" >&2; exit 2; }
    cp "$net" "$OUT/quantised.nnue"
    ;;
  caissa)
    clone "${CAISSA_REPO:-https://github.com/Witek902/Caissa}" "${CAISSA_REF:-master}" > "$OUT/CAISSA_COMMIT.txt"
    cd "$SRC/src"
    find . -name CMakeLists.txt -exec perl -pi -e 's/INTERPROCEDURAL_OPTIMIZATION TRUE/INTERPROCEDURAL_OPTIMIZATION FALSE/g; s/ -Werror//g' {} +
    cmake -S . -B build \
      -DCMAKE_BUILD_TYPE=Release \
      -DCMAKE_OSX_ARCHITECTURES=arm64 \
      -DTARGET_ARCH=aarch64-neon \
      -DCMAKE_POLICY_DEFAULT_CMP0069=OLD \
      -DCMAKE_INTERPROCEDURAL_OPTIMIZATION=FALSE
    cmake --build build --parallel "$JOBS" --target caissa
    net="$(find build/bin -maxdepth 1 -type f -name 'eval-*.pnn' | sort | tail -n1)"
    [ -s "$net" ] || { echo "No Caissa network found" >&2; exit 2; }
    cp "$net" "$OUT/eval-75.pnn"
    basename "$net" > "$OUT/CAISSA_NET_NAME.txt"
    cp build/bin/caissa "$OUT/caissa"
    ;;
  *)
    echo "No native macOS recipe for $ENGINE" >&2
    exit 2
    ;;
esac

chmod 0755 "$OUT/$ENGINE"
file "$OUT/$ENGINE"
file "$OUT/$ENGINE" | grep -q 'arm64' || { echo "$ENGINE is not an arm64 binary" >&2; exit 1; }
