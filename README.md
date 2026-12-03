# Godot Web export size report

Find out how much of a Godot Web build's download comes from the engine (`.wasm`) and how much comes from game content (`.pck`). Run it locally on an unpacked export. Python 3.8 or newer is the only dependency.

```sh
python3 godot_web_size.py ./web-build
python3 godot_web_size.py ./web-build --budget-mb 12 --json
```

Point the report at the top level of a single export, or at one file. It counts raw bytes and compresses each file independently with gzip level 9. If your build includes a matching `.br` or `.gz` file, it also prints its actual size on disk. All `.wasm` files in that directory count toward the engine share, including any custom modules. JSON output includes SHA-256 hashes. A gzip total above the optional decimal-MB budget exits with code 1, so the same command works in CI.

If the pack dominates, reducing textures or audio can affect more bytes than changing the engine. If the engine dominates, a smaller export template may help. For actual transfer sizes, inspect the browser's Network panel on a cold load. JavaScript, HTML, HTTP headers, server compression settings and caching all affect what a player downloads.

## Example from Godot 4.7-stable

The same offline 2D project was exported with two single-threaded release templates. These are measurements of the engine file alone, using decimal MB.

| Engine file | Raw bytes | Brotli level 9 bytes |
| --- | ---: | ---: |
| Official Godot template | 39,509,339 | 7,995,811 |
| LeanWeb 2D Offline | 26,893,115 | 5,004,506 |

The difference was 2,991,305 bytes with Brotli level 9. A game's asset pack is additional. You can check the official baseline by unpacking the 4.7-stable export templates, opening `templates/web_nothreads_release.zip`, and measuring `godot.wasm`. The official engine's SHA-256 begins with `7eda98958eb09135`. [Official Godot 4.7-stable release](https://github.com/godotengine/godot-builds/releases/tag/4.7-stable)

## Would LeanWeb fit this project?

The maintainer sells the template used in that comparison for 9 USDC on Base. It targets offline 2D games using GDScript and the Compatibility renderer. Its fixture exercised 2D physics, mouse input, browser audio, local saves, and Latin, Greek, and Cyrillic text in Chromium and Firefox. WebAssembly and WebGL 2 are required. [LeanWeb template and checkout](https://payaion.com/m/hjUoe8QT4Hgs)

Use the official template if your game needs any of these features:

- 3D, navigation, threading, GDExtension, or engine networking and multiplayer
- Advanced text shaping such as Arabic, Hebrew, Indic scripts, ligatures, or advanced OpenType features
- SVG, BMP, TGA, HDR, EXR, DDS, KTX, Basis, compressed texture importers, glTF, or FBX
- Regular expressions, ZIP, XR, camera, noise, the optional raycast module, Theora, or interactive music

The ZIP includes the prebuilt template, build profile, fixture and rollback instructions. The template and its documentation were made with AI assistance. Check a release export on your target browser and host before shipping.

## Shipping a Godot 4.7 Web game

For animation imports, localization handoffs, audio loop editing, Twine playtesting and Tiled collision baking, see the [game development tools and sample workflows](GAME-TOOLS.md).

Two related paid tools from the same maintainer:

- **Web Upload Kit, 5 USDC.** Validate the exported files and create a portal ZIP with `index.html` at the root. It handles the stock single-threaded Web preset. [Package a Web export](https://payaion.com/m/159xAVg4YDiV)
- **Save Journal, 7 USDC.** Keep two generations of local game progress and recover the older one after an interrupted write. The included example shows a visit counter surviving a browser reload. [Add recoverable saves](https://payaion.com/m/D7mPcBCSFjWP)
