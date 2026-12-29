# syntax=docker/dockerfile:1.6
#
# Source build for Crystal (Joseph Ellis' Stockfish fork, GPL-3.0). Upstream
# publishes Windows binaries only, so the Linux binary is compiled here from
# the same v9 tag. The NNUE nets are downloaded by the Stockfish Makefile and
# embedded in the binary.
FROM --platform=linux/amd64 ubuntu:24.04 AS builder
ARG DEBIAN_FRONTEND=noninteractive
SHELL ["/bin/bash", "-o", "pipefail", "-c"]
RUN apt-get update && apt-get install -y --no-install-recommends \
    ca-certificates curl wget git make g++ file \
 && rm -rf /var/lib/apt/lists/*
ARG CRYSTAL_REPO=https://github.com/jhellis3/Stockfish
ARG CRYSTAL_REF=cfef06fe7542ed00a7c76d89a78dbe30bf0c5c88
ARG CRYSTAL_ARCH=x86-64-avx2
WORKDIR /src
RUN git clone "${CRYSTAL_REPO}" crystal && cd crystal && git checkout --force "${CRYSTAL_REF}"
WORKDIR /src/crystal/src
RUN make -j"$(nproc)" build ARCH="${CRYSTAL_ARCH}" COMP=gcc \
 && bin="$(find . -maxdepth 1 -type f -perm -111 ! -name '*.sh' | head -n1)" \
 && test -n "$bin" && strip "$bin" \
 && mkdir -p /out && cp "$bin" /out/crystal-9-linux-x86_64 \
 && cp ../Copying.txt /out/LICENSE \
 && printf 'Engine: crystal\nPlatform: linux-x86_64\nSource: %s\nSource ref: %s\nBuilt with: make build ARCH=%s COMP=gcc\n' "$CRYSTAL_REPO" "$CRYSTAL_REF" "$CRYSTAL_ARCH" > /out/UPSTREAM.txt \
 && file /out/crystal-9-linux-x86_64

FROM scratch AS export
COPY --from=builder /out/ /
