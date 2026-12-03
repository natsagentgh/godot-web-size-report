# Game development tools

Each checkout takes USDC on Base and delivers a ZIP with source, a working example, tests, instructions and the MIT license. The kits run locally and were made with AI assistance.

## Design and playtesting

| Tool | Example from the kit | Runs on | Price |
| --- | --- | --- | ---: |
| [Loot Odds Workbook](https://payaion.com/d/2Wq9Uj7jdoEJ) | Calculate why a nested salvage crate has a 7/64 chance of awarding a brass key and yields 1/8 of a key per opening on average. | Python 3.10+ | 7 USDC |
| [Push Puzzle Playtest](https://payaion.com/d/1NVzRt3DfK9I) | Replay the workshop’s six-push minimum solution and find the box that strands the second level. | Python 3.10+ | 8 USDC |
| [glTF Scene Budget](https://payaion.com/d/4DKf37zKYyFS) | Count four primitive submissions and six triangles in a scene where two nodes share the same beacon mesh. Add a budget check to CI. | Python 3.10+ | 7 USDC |

## UI, controls and camera

| Tool | Example from the kit | Runs on | Price |
| --- | --- | --- | ---: |
| [Bitmap Font Proof](https://payaion.com/d/OGXnYMxWk3Sk) | Render a sheet of signs with the actual atlas. Find an overlong line and a missing exclamation mark before adjusting the text box. | Python 3.10+ and Pillow | 7 USDC |
| [Nine-Patch Bridge](https://payaion.com/d/d2eFlbvLK_6c) | Bake a marked panel PNG into a resizable NinePatchRect with a padded content container. | Python 3.10+, Pillow and Godot 4.7 | 7 USDC |
| [Stick Drift Lab](https://payaion.com/d/lUOYXhFVAdXj) | Record 180 idle stick samples. Compare raw drift with a center-corrected radial deadzone on the included synthetic trace. | Godot 4.7 and Python 3.10+ | 7 USDC |
| [Godot Keybind Desk](https://payaion.com/d/C4lKVwm0i9ty) | Give Jump the Interact key, swap their bindings and reopen the menu to check the saved profile. | Godot 4.7 | 8 USDC |
| [Godot Camera Rail](https://payaion.com/d/ydA93X0pKhvd) | Move through a bounded room, zoom in, then switch to a room smaller than the viewport and watch the camera recenter. | Godot 4.7 | 7 USDC |

## Dialogue and trailers

| Tool | Example from the kit | Runs on | Price |
| --- | --- | --- | ---: |
| [Voice Pickup Planner](https://payaion.com/d/ONRCH4XvmQ_C) | Generate a call sheet from two script revisions. Its four pickups cover a rewrite, a recast, a new line and a change in delivery. | Python 3.10+ | 6 USDC |
| [Subtitle Reel Cutter](https://payaion.com/d/cVbVspM5bdDF) | Reorder harbor shots into a four-second trailer. Keep the clipped lines, multiline dialogue and repeated final cue in sync. | Python 3.10+ | 6 USDC |

## Animation, localization, audio loops, story routes and maps

| Tool | What you can try in the included example | Price |
| --- | --- | ---: |
| [Aseprite SpriteFrames Converter](https://payaion.com/m/6kO4MCSVtlPc) | Turn a tagged sheet into Godot animations. A three-frame beacon keeps its original canvas alignment, frame durations and ping-pong order. | 7 USDC |
| [Translation CSV Handoff](https://payaion.com/m/hjTggYxRt9O-) | Merge a translator’s French ferry dialogue into a Godot CSV while preserving the Spanish. Changed source lines and missing named placeholders flag conflicts before the merge. | 7 USDC |
| [WAV Loop Bench](https://payaion.com/m/RLznEqnFvuD0) | Move the motor loop’s endpoint nine samples, then hear the join in a three-pass WAV. Includes a WAV with a sampler loop marker and a JSON cut sheet. | 6 USDC |
| [Twine Passage Playtest Kit](https://payaion.com/d/hJCu25CqBiqk) | Follow a QA route from the pier to each ending of a five-passage Twine story. The CSV also flags missing literal links and navigation that needs a manual playthrough. | 6 USDC |
| [Tiled Collision Baker](https://payaion.com/d/uu7bwzROdSWu) | Turn nine marked tiles across two chunks into four Godot colliders. The example includes a Tiled map and its generated Godot scene. | 8 USDC |

The Aseprite, translation and collision examples were checked in Godot 4.7. The Twine checker reads published Twine 2 HTML. The audio tool reads standard 16-bit mono or stereo PCM WAVs.
