# syntax=docker/dockerfile:1.6
#
# Source build for Rodent IV (Pawel Koziol, GPL-3.0). Upstream has no
# tagged releases and no Linux binary, so a pinned commit is compiled here.
# Rodent finds its data next to the executable: personalities/ (39 playing
# styles plus basic.ini) and books/ are shipped alongside the binary.
FROM --platform=linux/amd64 ubuntu:24.04 AS builder
ARG DEBIAN_FRONTEND=noninteractive
SHELL ["/bin/bash", "-o", "pipefail", "-c"]
RUN apt-get update && apt-get install -y --no-install-recommends \
    ca-certificates git make g++ file \
 && rm -rf /var/lib/apt/lists/*
ARG RODENT_REPO=https://github.com/nescitus/rodent-iv
ARG RODENT_REF=5760f4752a84172ffc20fa28f542bdf86f77dcec
WORKDIR /src
RUN git clone "${RODENT_REPO}" rodent && cd rodent && git checkout --force "${RODENT_REF}"
WORKDIR /src/rodent/sources
RUN mkdir -p /out \
 && g++ -w -Wfatal-errors -pipe -DNDEBUG -O3 -fno-rtti -finline-functions -std=c++14 src/*.cpp -o /out/rodentIV -static -s -pthread \
 && cp -r ../personalities ../books /out/ \
 && cp ../LICENSE /out/LICENSE \
 && printf 'Engine: rodent\nPlatform: linux-x86_64\nSource: %s\nSource ref: %s\n' "$RODENT_REPO" "$RODENT_REF" > /out/UPSTREAM.txt \
 && file /out/rodentIV

FROM scratch AS export
COPY --from=builder /out/ /
