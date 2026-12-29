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

## Engines

Built for the platforms marked below (`linux-x86_64`, `windows-x86_64`, `macos-silicon`). Regenerate this table with `python3 scripts/gen_readme_engines.py`.

<!-- engines:start -->
72 engines.

| Engine | Id | Version | Style | License | Linux | Windows | macOS |
| --- | --- | --- | --- | --- | :-: | :-: | :-: |
| Akimbo | `akimbo` | 1.0.0 | Balanced | MIT | ✓ | ✓ | – |
| Arasan | `arasan` | 25.3 | Balanced | MIT | ✓ | ✓ | – |
| Avalanche | `avalanche` | 2.1.0 | Balanced | MIT | ✓ | ✓ | ✓ |
| Berserk | `berserk` | 13 | Balanced | GPL-3.0 | ✓ | ✓ | – |
| BlackCore | `blackcore` | 6.0 | Balanced | GPL-3.0 | ✓ | ✓ | – |
| Caissa | `caissa` | 1.25.4 | Aggressive | MIT | ✓ | ✓ | ✓ |
| Carp | `carp` | 3.0.1 | Balanced | GPL-3.0 | ✓ | ✓ | – |
| Cheers | `cheers` | 1.0.0 | Balanced | Open source; audit upstream license | ✓ | ✓ | – |
| chess.cpp | `chess-cpp` | 4.10 | Balanced | GPL-3.0 | ✓ | ✓ | – |
| Clarity | `clarity` | 8.0.0 | Balanced | GPL-3.0 | – | ✓ | – |
| Clover | `clover` | 9.1 | Balanced | GPL-3.0 | ✓ | – | ✓ |
| Crystal | `crystal` | 9 | Analysis and puzzles | GPL-3.0 | ✓ | ✓ | – |
| Drofa | `drofa` | 4.1.0_fix | Balanced | GPL-3.0 | – | ✓ | – |
| Equisetum | `equisetum` | 1.0.0 | Balanced | GPL-3.0 | – | ✓ | – |
| Ethereal | `ethereal` | 14.25 | Positional | GPL-3.0 | ✓ | – | ✓ |
| Frozenight | `frozenight` | 6.0.0 | Balanced | Open source; audit upstream license | ✓ | ✓ | – |
| Halogen | `halogen` | 16.0.0 | Balanced | GPL-3.0 | ✓ | ✓ | ✓ |
| Hobbes | `hobbes` | 4.0 | Balanced | MIT | ✓ | ✓ | ✓ |
| Igel | `igel` | 3.6.0 | Balanced | GPL-3.0 | – | ✓ | – |
| Koivisto | `koivisto` | 9.0 | Balanced | GPL-3.0 | ✓ | ✓ | – |
| Laser | `laser` | 1.7 | Balanced | GPL-3.0 | – | ✓ | – |
| LCZero CPU | `lc0-cpu` | 0.32.1 | Neural Network | GPL-3.0 | ✓ | ✓ | ✓ |
| LCZero GPU | `lc0-gpu` | 0.32.1 | Neural Network | GPL-3.0 | ✓ | ✓ | ✓ |
| Leorik | `leorik` | 3.2.1 | Balanced | MIT | ✓ | ✓ | ✓ |
| Maia 1100 CPU | `maia-1100-cpu` | Maia weights + LCZero 0.32.1 | Human-like | GPL-3.0 | ✓ | ✓ | ✓ |
| Maia 1100 GPU | `maia-1100-gpu` | Maia weights + LCZero 0.32.1 | Human-like | GPL-3.0 | ✓ | ✓ | ✓ |
| Maia 1500 CPU | `maia-1500-cpu` | Maia weights + LCZero 0.32.1 | Human-like | GPL-3.0 | ✓ | ✓ | ✓ |
| Maia 1500 GPU | `maia-1500-gpu` | Maia weights + LCZero 0.32.1 | Human-like | GPL-3.0 | ✓ | ✓ | ✓ |
| Maia 1900 CPU | `maia-1900-cpu` | Maia weights + LCZero 0.32.1 | Human-like | GPL-3.0 | ✓ | ✓ | ✓ |
| Maia 1900 GPU | `maia-1900-gpu` | Maia weights + LCZero 0.32.1 | Human-like | GPL-3.0 | ✓ | ✓ | ✓ |
| Maia 2 CPU | `maia2-cpu` | 1.0.3 | Human-like | MIT | ✓ | ✓ | – |
| Maia 2 GPU | `maia2-gpu` | 1.0.3 | Human-like | MIT | ✓ | ✓ | – |
| Maia 3 23M CPU | `maia3-23m-cpu` | 1.1.0 | Human-like | AGPL-3.0 | ✓ | ✓ | – |
| Maia 3 23M GPU | `maia3-23m-gpu` | 1.1.0 | Human-like | AGPL-3.0 | ✓ | ✓ | – |
| Maia 3 5M CPU | `maia3-5m-cpu` | 1.1.0 | Human-like | AGPL-3.0 | ✓ | ✓ | – |
| Maia 3 5M GPU | `maia3-5m-gpu` | 1.1.0 | Human-like | AGPL-3.0 | ✓ | ✓ | – |
| Maia 3 79M CPU | `maia3-79m-cpu` | 1.1.0 | Human-like | AGPL-3.0 | ✓ | ✓ | – |
| Maia 3 79M GPU | `maia3-79m-gpu` | 1.1.0 | Human-like | AGPL-3.0 | ✓ | ✓ | – |
| Marvin | `marvin` | 6.3.0 | Balanced | GPL-3.0 | ✓ | ✓ | – |
| Minic | `minic` | 3.46 | Balanced | GPL-3.0 | ✓ | ✓ | – |
| Nalwald | `nalwald` | 19 | Balanced | Open source; audit upstream license | ✓ | ✓ | – |
| Obsidian | `obsidian` | 16.0 | Balanced | GPL-3.0 | ✓ | ✓ | – |
| Patricia | `patricia` | 5.1 | Hyper Aggressive | MIT | ✓ | ✓ | ✓ |
| Pawnocchio | `pawnocchio` | 2.0.1 | Balanced | GPL-3.0 | ✓ | ✓ | ✓ |
| Peacekeeper | `peacekeeper` | 3.01 | Balanced | GPL-3.0 | – | ✓ | – |
| Pedantic | `pedantic` | 0.6.2 | Balanced | MIT | – | ✓ | – |
| PlentyChess | `plentychess` | 8.0.0 | Balanced | GPL-3.0 | ✓ | ✓ | ✓ |
| Polaris | `polaris` | 1.8.1 | Balanced | GPL-3.0 | – | ✓ | – |
| Princhess | `princhess` | 0.21.0 | Tactical | GPL-3.0 | ✓ | ✓ | – |
| Reckless | `reckless` | 0.9.0 | Balanced | AGPL-3.0 | ✓ | ✓ | ✓ |
| Renegade | `renegade` | 1.2.0 | Balanced | MIT | ✓ | ✓ | – |
| Rice | `rice` | 8.0.0 | Balanced | GPL-3.0 | – | ✓ | – |
| Rodent IV | `rodent` | 0.33 | Personalities | GPL-3.0 | ✓ | ✓ | – |
| RubiChess | `rubichess` | 20240817 | Balanced | GPL-3.0 | ✓ | ✓ | – |
| Seer | `seer` | 2.8.0 | Balanced | GPL-3.0 | – | ✓ | – |
| Serendipity | `serendipity` | 1.0 | Balanced | AGPL-3.0 | – | ✓ | – |
| ShashChess | `shashchess` | 43 | Analysis and puzzles | GPL-3.0 | ✓ | ✓ | – |
| Sirius | `sirius` | 9.0 | Balanced | Open source; audit upstream license | ✓ | ✓ | – |
| Smallbrain | `smallbrain` | 7.0.0 | Balanced | GPL-3.0 | – | ✓ | – |
| Stockfish 16 | `stockfish-16` | 16.1 | Aggressive | GPL-3.0 | ✓ | ✓ | ✓ |
| Stockfish 17 | `stockfish-17` | 17 | Aggressive | GPL-3.0 | ✓ | ✓ | ✓ |
| Stockfish 18 | `stockfish-18` | 18 | Aggressive | GPL-3.0 | ✓ | ✓ | ✓ |
| Stockfish 19 | `stockfish-19` | 19 | Aggressive | GPL-3.0 | ✓ | ✓ | ✓ |
| Stormphrax | `stormphrax` | 7.0.0 | Balanced | GPL-3.0 | ✓ | ✓ | – |
| Tcheran | `tcheran` | 14.0 | Balanced | AGPL-3.0 | ✓ | ✓ | ✓ |
| Texel | `texel` | 1.12 | Balanced | GPL-3.0 | ✓ | ✓ | – |
| Triumviratus | `triumviratus` | 9.0 | Balanced | GPL-3.0 | ✓ | ✓ | ✓ |
| Velvet | `velvet` | 8.1.1 | Adjustable | GPL-3.0 | ✓ | ✓ | ✓ |
| Viridithas | `viridithas` | 15.0.0 | Tactical | MIT | ✓ | – | – |
| Wahoo | `wahoo` | 4.0.0 | Balanced | MIT | ✓ | ✓ | – |
| Weiss | `weiss` | 2.0 | Balanced | GPL-3.0 | – | ✓ | – |
| Zero Elo | `zero-elo` | 0.2.0 | Plays to lose | Apache-2.0 | ✓ | ✓ | ✓ |
<!-- engines:end -->

Notes:

- **Human-like:** the Maia engines predict human moves rather than searching. Maia 1 (`maia-*`) runs on lc0, Maia 2 (`maia2-*`) and Maia 3 (`maia3-*`, one engine per network size) are standalone ONNX Runtime engines.
- **Personality and fun:** `rodent` (39 playing styles), `velvet` (Normal/Risky style, adjustable Elo), `patricia` (aggression), `zero-elo` (tries to lose).
- **Puzzles and analysis:** `shashchess` and `crystal` are Stockfish derivatives aimed at tactical, fortress and mate positions.
- `*-gpu` engines need an NVIDIA GPU with a CUDA runtime installed.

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
