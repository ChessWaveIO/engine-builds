FROM alpine:3.20 AS fetch

ARG ASSET_URL=https://github.com/Matthies/RubiChess/releases/download/20240817/RubiChess-20240817.zip
ARG ASSET_SHA256=03f613173cdd34998d8a01e972d8348791d11369c1506e96cc33467a1666bf86
# AVX2 build (the de-facto baseline for distributed engines; the plain x86-64
# asset is an unoptimised fallback).
ARG ASSET_PATH=RubiChess-20240817/linux/RubiChess-20240817_x86-64-avx2
ARG BINARY_NAME=RubiChess-20240817_x86-64-avx2
# RubiChess does not embed its NNUE: the net must sit next to the binary or the
# engine prints "Failed to open network" and never answers `go`.
ARG NET_PATH=RubiChess-20240817/nn-bc638d5ec9-20240730.nnue
ARG LICENSE_URL=https://raw.githubusercontent.com/Matthies/RubiChess/master/copying
ARG SOURCE_REF=20240817

RUN apk add --no-cache curl unzip
RUN set -eux; \
    mkdir -p /out /tmp/asset; \
    curl -fsSL "$ASSET_URL" -o /tmp/asset/download.zip; \
    echo "$ASSET_SHA256  /tmp/asset/download.zip" | sha256sum -c -; \
    unzip -q /tmp/asset/download.zip -d /tmp/asset; \
    cp "/tmp/asset/$ASSET_PATH" "/out/$BINARY_NAME"; \
    chmod 0755 "/out/$BINARY_NAME"; \
    cp "/tmp/asset/$NET_PATH" /out/; \
    curl -fsSL "$LICENSE_URL" -o /out/LICENSE || true; \
    printf 'Engine: rubichess\nPlatform: linux-x86_64\nSource ref: %s\nAsset: %s\nAsset SHA256: %s\n' "$SOURCE_REF" "$ASSET_URL" "$ASSET_SHA256" > /out/UPSTREAM.txt

FROM scratch AS export
COPY --from=fetch /out/ /
