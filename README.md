# Chesswave Link Engines

Official chess engine release builds for Chesswave Link.

This repository packages open-source UCI chess engines for the platforms supported by Chesswave Link. Release assets are published as one `.tar.gz` archive per engine and platform.

## Releases

GitHub Actions publishes release assets from `.github/workflows/release-engines.yml`.

Asset names do not include the release version because the GitHub release tag already provides it:

```text
<engine>-<platform>.tar.gz
```

Examples:

```text
stockfish-19-linux-x86_64.tar.gz
caissa-macos-silicon.tar.gz
patricia-windows-x86_64.tar.gz
```

Each archive contains the engine files at the archive root, without an extra wrapping directory or `./` path prefix.

## Platforms

- `linux-x86_64`
- `macos-silicon`
- `windows-x86_64`

Not every engine is available on every platform. See each engine's `engine.yaml` for the exact platform matrix, binary name, and required companion files.

## Build Types

Some engines are built from source in this repository with Docker-backed Makefile targets:

- `caissa`
- `clover`
- `ethereal`
- `patricia`
- `viridithas`
- `crystal` (Linux; Windows is imported from the upstream release)
- `rodent` (Linux and Windows, with its `personalities/` and `books/` folders)

Some engines are packaged from upstream release assets:

- `akimbo`
- `arasan`
- `avalanche`
- `berserk`
- `blackcore`
- `carp`
- `cheers`
- `chess-cpp`
- `clarity`
- `drofa`
- `equisetum`
- `frozenight`
- `halogen`
- `hobbes`
- `igel`
- `koivisto`
- `laser`
- `lc0-cpu`
- `lc0-gpu`
- `leorik`
- `maia-1100-cpu`
- `maia-1100-gpu`
- `maia-1500-cpu`
- `maia-1500-gpu`
- `maia-1900-cpu`
- `maia-1900-gpu`
- `maia2-cpu`
- `maia2-gpu`
- `maia3-23m-cpu`
- `maia3-23m-gpu`
- `maia3-5m-cpu`
- `maia3-5m-gpu`
- `maia3-79m-cpu`
- `maia3-79m-gpu`
- `marvin`
- `minic`
- `nalwald`
- `obsidian`
- `pawnocchio`
- `peacekeeper`
- `pedantic`
- `plentychess`
- `polaris`
- `princhess`
- `reckless`
- `renegade`
- `rice`
- `rubichess`
- `seer`
- `serendipity`
- `shashchess`
- `sirius`
- `smallbrain`
- `stockfish-16`
- `stockfish-17`
- `stockfish-18`
- `stockfish-19`
- `stormphrax`
- `tcheran`
- `texel`
- `triumviratus`
- `velvet`
- `wahoo`
- `weiss`
- `zero-elo`

Every Linux build is started on the CI runner and must answer the UCI `stop` command promptly (`scripts/uci_stop_check.py`), because the app's analysis features depend on it. Engines that ignore `stop` are not shipped.

Release-imported Linux engines use Dockerfiles where available so the CI path is consistent with source-built Linux engines.

## Local Builds

Build one engine:

```bash
./scripts/build_one.sh caissa linux-x86_64 v1.0.0
```

Build every engine directory for a platform:

```bash
./scripts/build_all.sh v1.0.0 linux-x86_64
```

Build outputs are written to:

```text
out/<version>/<platform>/<engine>/
```

## Repository Layout

- `.github/workflows/release-engines.yml` - release workflow
- `engines/<engine>/engine.yaml` - engine metadata consumed by Chesswave Link
- `engines/<engine>/Makefile` - per-engine build or import entrypoint
- `scripts/build_one.sh` - build/import one engine for one platform
- `scripts/build_all.sh` - run `build_one.sh` for all engine directories
- `scripts/import_release_asset.sh` - import an upstream binary release asset

## Licensing

Most engines here are GPL-3.0 or permissively licensed. The `maia3-*` engines are **AGPL-3.0** (both the Maia-3 weights and the maia3-uci engine): they may be redistributed, but the bundled `LICENSE` and `NOTICE` files must stay with the binaries and the corresponding source must remain available — it is published at <https://github.com/chesswaveio/maia3-uci>.

Each engine remains licensed by its upstream project. Engine metadata includes homepage, source repository, license, and release provenance where available.
