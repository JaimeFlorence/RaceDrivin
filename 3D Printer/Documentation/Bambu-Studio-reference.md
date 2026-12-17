# Bambu Studio Reference (for the Bambu Lab P3C on macOS)

Compiled 2026-12-16. Facts marked **[verified]** were checked against GitHub release notes, the GitHub wiki, or the BambuStudio source/profile files on the date above. Facts marked **[unverified]** come from third-party sources or general knowledge of earlier Bambu Studio versions; check them in the app.

> Note: wiki.bambulab.com and bambulab.com refused automated fetches (HTTP 402/403) during this research, so official-wiki content below comes from search-result excerpts and from the GitHub repository (release notes, wiki, source code, printer profiles), which is the canonical source for the slicer itself.

---

## 1. Versions, P3C support, installation

### Current version [verified]
| Version | Date | Notes |
|---|---|---|
| **2.9.2.65** (tag `v02.09.02.65`) | **2026-12-08** | Latest public release. Bug fixes only: filament_volume_map out-of-bounds crash after syncing filaments, "Open Model" disabled in Print History, Windows 11 certificate issue. |
| **2.9.2** (`v02.09.02.62`) | **2026-11-24** | **Added P3C support.** Also: H2D mixed nozzle diameter printing, decimal sparse infill density, split parts into objects, per-filament print times in preview, cloud-to-LAN send fallback, flush volume limit raised to 2000 mm³. |
| 2.9.1 (`v02.09.01.70`) | 2026-11-03 | Added H3C + mixed-nozzle-diameter slicing; Color Matching (mixed colour) workflow; Bambu PLA Palette kit; included 2.8.3/2.8.4 beta features (sub-top infill pattern, Archimedean ironing, separate initial-layer infill line width, illustrated parameter tips). |
| 2.8.4 beta | 2026-09-22 | macOS 26/27 Device-tab lag fix build 02.08.04.61. |

**Use 2.9.2.65 or newer for the P3C.** Bundled system profile set (`resources/profiles/BBL.json`) is version `02.09.00.89`.

P3C-relevant notes from the 2.9.2 release:
- "Studio now supports the Bambu Lab P3C multi-nozzle 3D printer. It can carry up to seven print heads at the same time, and each print head has its own independent feeding and heating system... a relay print between two filaments can be completed in as little as 6 seconds."
- H3C & P3C in single-diameter mode: first-layer **infill** line width with a 0.2 mm nozzle is now 0.6 mm (better adhesion).
- Known issue: the P3C's optional **drying module** power-adapter state is checked only by firmware; starting drying without the drying adapter connected may do nothing.
- Known issue: multi-diameter mixed printing is still being refined; estimated support/wipe-tower sizes can differ from the real print.

### P3C hardware context (from launch coverage, [unverified] except where noted)
- SwapTek tool changer, 7 tool slots; ships with 5 PrintTools in standard combos, expandable to 7.
- Build volume 256 × 256 × 260 mm (`printable_height` = 260 in the profile **[verified]**). Enclosed, no actively heated chamber, nozzles up to 300 °C, hardened steel nozzles.
- AMS 3P integrated; external AMS / AMS 2 Pro / AMS HT (up to 4) attach through **PrintTool 1** via the P3C External AMS Filament Buffer. Spools in the AMS 3P are loaded by hand.
- Nozzle sizes 0.2 / 0.4 / 0.6 / 0.8 mm; a 2.85 mm TPU PrintTool exists.
- Priced from US$1,149.

### What the P3C profile contains [verified, from `resources/profiles/BBL/machine/Bambu Lab P3C*.json`]
- Printer presets: `Bambu Lab P3C 0.4 nozzle` (default), `... 0.2 nozzle`, `... 0.6 nozzle`, `... 0.8 nozzle`. Model id `N11`.
- Default process: `0.20mm Standard @BBL P3C`. Others include `0.08mm High Quality`, `0.12mm High Quality`, `0.16mm Standard/High Quality`, `0.20mm High Quality`, `0.24mm Standard @BBL P3C`, plus nozzle-specific ones (e.g. `0.10mm Standard @BBL P3C 0.2 nozzle`, `0.30mm Standard @BBL P3C 0.6 nozzle`, `0.40mm Standard @BBL P3C 0.8 nozzle`).
- Default filament: `Bambu PLA Basic @BBL P3C`. Filament presets follow the pattern `<Name> @BBL P3C[ <d> nozzle]`, e.g. `Bambu PLA Matte @BBL P3C`, `Bambu PETG HF ...`, `Bambu ABS @BBL P3C`, `Bambu ASA @BBL P3C`, `Bambu PAHT-CF @BBL P3C`, `Bambu TPU 95A HF @BBL P3C`, `Generic PLA @BBL P3C`.
- Default plate: **Textured PEI Plate**. Marked *not supported*: Cool Plate, Smooth PEI / High Temp Plate, 3D Effect Plate.
- `extruder_max_nozzle_count` = 7, `handle_hotend_as_extruder` = 1 (each PrintTool is treated as an extruder), extruder variants `Direct Drive Standard`, `Direct Drive High Flow`, `Direct Drive TPU285`, `machine_switch_extruder_time` = 4 s, `enable_pre_heating` = 1, separate hotend heating (7.5 °C/s) and cooling-on-rack rates used for pre-heat planning.

### Installing on macOS
1. Download `Bambu_Studio_v02.09.02.65-<build>.dmg` from https://bambulab.com/en/download/studio or the GitHub release assets (there is one macOS DMG per release).
2. Open the DMG, drag **BambuStudio.app** to **Applications**, eject the DMG.
3. First launch: if Gatekeeper complains, right-click > Open. On first run, sign in to Bambu account (optional), select region, pick printer **Bambu Lab P3C** + nozzle sizes, and choose filaments. Studio downloads the **Bambu Network Plugin** on first launch (needed for Device tab / sending prints).
4. Requirements: macOS 11+ per third-party guides [unverified]; reports say the macOS build is universal (Intel + Apple Silicon) [unverified].
5. This Mac is a current machine already used for printing. Check that the installed Bambu Studio is 2.9.2 or later.
6. Paths:
   - App binary (CLI): `/Applications/BambuStudio.app/Contents/MacOS/BambuStudio`
   - User data / presets: `~/Library/Application Support/BambuStudio/` (user presets under `user/<user-id>/{machine,process,filament}/`, system profiles cached under `system/`), logs under `.../log/` (2.9.2 added Help > Show Log Folder).
7. Linux alternatives: AppImage (Ubuntu 22.04/24.04) or Flathub `com.bambulab.BambuStudio`.

---

## 2. UI workflow

### Top-level tabs
- **Home**: recent projects, MakerWorld browse, online models.
- **Prepare**: build the plate. Left sidebar: printer preset + plate type, filament list (one entry per slot/colour), process preset with Global vs Objects tabs. 3D view in the centre with toolbar.
- **Preview**: after **Slice plate** (or Slice all), shows toolpaths with a layer slider (right) and move slider (bottom). Colour schemes: Line type, Layer height, Speed, Flow, Fan, Temperature, Filament, and (2.9.2) per-nozzle/per-filament info per move; per-object colouring can be enabled in Preferences. Shows time and filament estimates per plate and per filament.
- **Device**: live view (camera), temperatures, fans, AMS slots and filament info, print control (pause/stop/speed level), HMS error messages, SD-card/storage files, firmware updates. Needs the network plugin and either cloud binding or LAN connection.
- **Project**: project notes, bill of materials, pictures (used for MakerWorld uploads).
- **Calibration**: flow dynamics, flow rate, max volumetric speed (see section 5).

### Plates
- A project can contain many plates; each plate slices to its own `plate_N.gcode`. Add with the "+" plate icon; each plate has buttons to arrange, orient, lock, and per-plate settings (plate type, print sequence By layer / By object, first-layer filament order, filament grouping/nozzle mapping on multi-nozzle printers).
- **Arrange** (`A`) and **Auto-orient** (`Q`) work per plate or globally.
- "Print plate" sends the current plate; "Print all" sends all.

### Objects, parts, modifiers, negative parts (right-click an object in the 3D view or object list)
- **Object**: top-level item with its own instances (copies, `+`/`-` keys).
- **Part**: an additional mesh inside an object (Add part > Load / Box / Cylinder / Sphere / Slab / Text / SVG). Parts merge with the object and can each be assigned a different filament.
- **Negative part**: subtracts its volume from the object (holes, cut-outs, recessed text).
- **Modifier**: an invisible volume; anything inside it gets different settings (e.g. more walls, 100% infill around a screw hole, different infill pattern).
- **Support blocker / Support enforcer**: volumes that suppress or force support.
- **Height range modifier**: change settings for a Z range (Object list > right-click > Height range modifier).
- Per-object settings: right-click > Add settings (Quality, Strength, Support, Speed...) or select the object and use the **Objects** tab of the process panel.
- Split: **To objects** / **To parts** (2.9.2 also lets you split selected parts into new objects).
- **Boolean operations** (mesh boolean tool): union, difference, intersection between parts/objects.
- **Cut tool** (`C`): planar cut, with connectors (plugs/dowels) and dovetail options.
- **Simplify model**, **Fix model** (repair via Netfabb-like service on Windows only; macOS relies on built-in repair) [partly unverified].

### Text / emboss tool (`T`)
- Right-click object > Add part / Negative part / Modifier > **Text**, or toolbar Text tool.
- Choose font (system fonts), size, height (emboss depth), bold/italic, line spacing, character spacing.
- "Surface" option wraps text onto curved surfaces; text can be placed by clicking on a face, then rotated.
- As a **part** -> raised text you can give its own filament (easy two-colour logos). As a **negative part** -> engraved text. As a **modifier** -> change settings only.
- **SVG import** works the same way (Add part > SVG, or drag an SVG onto an object) to emboss logos.

### Keyboard shortcuts (common)
`Cmd+I` import, `Cmd+S` save project, `Cmd+R` slice plate, `A` arrange, `Q` orient, `F` lay on face, `C` cut, `T` text, `N` paint colour (MMU painting), `L` support painting, `P` seam painting, `S` scale, `R` rotate, `M` move, `Del` delete, `0`-`6` camera views, `?` shortcut list. [unverified for 2.9 specifics]

### Simple vs Advanced mode
Toggle at the top of the process panel. Advanced exposes all parameters. Modified values show an orange "unlock/reset" icon; save as a user preset (stored locally and, if logged in, synced to cloud).

---

## 3. Key process settings

Process presets are grouped in tabs: **Quality, Strength, Speed, Support, Others** (and **Multimaterial** for multi-colour/multi-nozzle).

### Quality
- **Layer height**: thinner (0.08-0.12) = smoother curves and less stair-stepping, much longer prints. 0.20 is the standard for 0.4 nozzle. Max ~75% of nozzle diameter. **Initial layer height** usually 0.2 for adhesion.
- **Line width**: defaults around 0.42 for 0.4 nozzle; separate values for outer wall, inner wall, top surface, sparse/internal infill, support, and (since 2.8.3) **initial layer infill line width** separate from initial layer line width.
- **Seam**: position **Aligned** (seam in a line, often placed at a sharp corner), **Nearest**, **Back**, **Random** (scatters, adds zits everywhere). **Seam painting** tool (`P`) lets you paint where the seam should/shouldn't go. Scarf joint seam options (seam gap, scarf seam for contours/all, slope height, scarf steps) blend the seam to near-invisible on smooth outer walls. 2.9.2 improved seam placement on multi-colour models (hide seam deeper inside colour region).
- **Precision**: slice gap closing radius, resolution, arc fitting, X-Y hole/contour compensation (for tight fits), elephant foot compensation.
- **Ironing**: second pass with almost no flow over top surfaces for a smooth finish. Type: No ironing / Top surfaces / Topmost surface / All solid layers. Pattern (rectilinear, concentric, **Archimedean spiral** since 2.8.3), ironing flow (~10%), spacing (~0.15 mm), speed. Increases time; works best on flat tops.
- **Wall generator**: Classic or **Arachne** (variable line width; better for thin features and text).
- **Overhangs**: detect overhang walls, slow down for overhangs, overhang cooling.
- **Fuzzy skin** (Others tab in many versions): None / Contour / All walls; thickness (~0.3 mm) and point distance (~0.8 mm). Gives a textured, grip-like surface and hides layer lines. Can also be painted per-region in newer versions [unverified].

### Strength
- **Walls (wall loops)**: number of perimeters. 2 default; 3-4 for strength and more opaque parts; walls contribute more strength than infill. Option to order inner/outer walls ("inner-outer-inner" improves outer surface quality with overhangs) [option names vary by version].
- **Top/bottom shells**: number of top/bottom solid layers and minimum shell thickness. Too few top layers -> pillowing/holes on top. Rule of thumb: >= 0.8-1.0 mm top thickness.
- **Top surface pattern**: Monotonic (default, cleanest), Monotonic line, Rectilinear, Concentric, Hilbert, Archimedean chords, Octagram spiral. **Sub-top surface pattern** (since 2.8.3, default monotonic) is now separate from **internal solid infill pattern**.
- **Sparse infill density**: 10-20% typical for display models; 30-50% for functional parts. Since 2.9.2 decimals allowed (e.g. 12.5%).
- **Sparse infill patterns**: Grid, **Gyroid** (isotropic, quiet look, good default for strength in all directions), Cubic, Adaptive cubic, Support cubic, Triangles, Tri-hexagon, Honeycomb, 3D Honeycomb, Line, Rectilinear, Lightning (minimal, supports top surfaces only; fastest), Cross hatch, Concentric, Hilbert curve, Archimedean chords, Octagram spiral. 2.9.2 warns about vibration/noise with Honeycomb/3D Honeycomb/Gyroid at high acceleration; lower infill acceleration.
- **Infill/wall overlap**, **infill combination** (print infill every N layers), **Detect narrow internal solid infill**.
- Filament per feature: on multi-tool printers you can choose which filament prints walls, sparse infill, solid infill (Strength > Advanced).

### Speed / acceleration
- Speeds per feature: initial layer, outer wall (slowest, quality-critical), inner wall, sparse/internal solid infill, top surface, gap infill, support, travel, bridge.
- **Acceleration** per feature (normal printing, outer wall, inner wall, top surface, initial layer, travel). Lower outer-wall acceleration reduces ringing/ghosting.
- **Max volumetric speed** lives in the **filament** preset and caps everything: speed x line width x layer height must not exceed it. This is usually the real speed limiter; e.g. PLA Basic ~21 mm³/s, PLA Silk lower, PETG ~12-18, TPU much lower. Too high -> under-extrusion and clogs.
- Slow down for better layer cooling (filament cooling settings: min layer time).
- Printer-side speed levels (Silent/Standard/Sport/Ludicrous) can be changed during the print from the Device tab.

### Support
- **Enable support**, **Type**: `normal(auto)`, `tree(auto)`, `normal(manual)`, `tree(manual)` (manual = only where enforcers/painting say).
- **Style**: for tree: Tree Slim, Tree Strong, Tree Hybrid, Tree Organic; for normal: Grid, Snug.
- **Threshold angle** (default ~30°: faces steeper than this from horizontal get support), **On build plate only**, **Remove small overhangs**.
- **Top Z distance** (gap to model; ~0.2 for easy removal), **Bottom Z distance**, **interface layers** (top/bottom), interface pattern and spacing, base pattern and spacing.
- **Support/raft filament** and **support interface filament**: use a dedicated support material (e.g. Bambu Support for PLA / PLA-PETG interface) on a separate tool for near-perfect undersides. On a tool changer this costs almost nothing in time because there is no purge of the main tool [unverified quantitatively].
- **Support painting** (`L`): paint "enforce" or "block" regions directly on the model; "smart fill" and highlight overhang areas.
- **Raft layers**: for warping-prone materials or tiny contact areas.

### Bed adhesion (Others tab)
- **Brim**: type Auto / Outer only / Inner only / Outer and inner / Mouse ear / Painted (brim ears painted per corner) / No brim; width; brim-object gap (~0.1 mm makes removal easy).
- **Skirt**: loops, distance, height.
- Textured PEI (P3C default) hides first-layer imperfections and releases parts when cooled; glue stick only for PETG/TPU on smooth plates (not supported on P3C profile anyway).

### Others
- **Spiral vase** (single wall, no top, continuous Z), **print sequence** By layer / By object, **timelapse** (traditional/smooth; smooth needs a prime tower), **G-code output** options, **post-processing scripts** (not supported in CLI), **slicing mode**, **exclude objects** label support (lets you skip failed objects mid-print from the Device tab).

---

## 4. Multi-colour / multi-material workflow

### Assigning filaments
- Left sidebar filament list: each entry = one filament (colour + type). Click the colour square to set colour; `+` to add (project limit 32 filaments; mixed-colour filaments don't count since 2.9.1).
- Sync from printer: the sync button pulls the filaments currently loaded in AMS/PrintTools (type + colour) from the Device.
- Assign per object/part: select in object list and click the filament number column, or right-click > Change filament. Keyboard `1`-`9` sets filament on selected object in some versions [unverified].
- **Colour painting** (`N`): brush (circle/sphere), **smart fill** (fills a connected region bounded by angle), **height range** fill (bands), gap fill, "edge detection" option. Paint each colour with filament number keys. Since 2.9.2 there's a cross-part colour penetration option (paint on a part's top/bottom can penetrate into adjacent parts).
- **Texture/image import** (2.8-2.9): import textured OBJ/3MF or images, quantize colours and map to filaments; colour mixing (sub-layer colour mixing, "Color Matching", Bambu PLA Palette kit) creates apparent extra colours by mixing layers of a few filaments.

### Prime tower (wipe tower) and flushing
- When filament changes within a layer, the old filament must be purged. On **single-nozzle** printers with AMS, purging goes to the poop chute plus the prime tower; flush volumes can be large (hundreds of mm³ per change).
- **Flush volumes** dialog (left sidebar "Flushing volumes"): matrix of mm³ purged for each from->to colour pair, auto-calculated from colour difference with a multiplier. Dark-to-light needs more. 2.9.2 raised the manual max to 2000 mm³ (firmware may cap it).
- **Flush into objects' infill / support / dedicated object**: reuse purge into sparse infill or a sacrificial object (Object right-click > Flush options).
- **Prime tower** settings: width, brim, position (drag on plate), "prime volume", rib wall / tower type. Needed for multi-colour on most printers; also stabilizes nozzle pressure after a change.

### Tool-changer / multi-nozzle specifics (H2D, H3C, P3C)
- H2D: two nozzles (left/right). H3C and P3C: **multi-nozzle tool changers** (P3C up to 7 PrintTools). In the profile each PrintTool is treated as an extruder (`handle_hotend_as_extruder`).
- **Why it matters**: each tool keeps its filament loaded and heated, so a colour change is a tool swap (~6 s per Bambu) with **almost no flushing** instead of a full unload/purge/reload. Expect far less waste and time per colour change than an AMS-only P1/X1, and you can use support-interface material freely.
- **Filament grouping / mapping** (plate-level `filament_map_mode`): `Auto For Flush` (assign filaments to tools to minimise purge), `Auto For Match` (match what is physically loaded), `Manual`, `Nozzle Manual`. When more filaments are used than tools, some tools are fed from the AMS and still need a filament switch with flushing on that tool.
- A **prime tower** is still generated (smaller) to re-prime a tool that has been sitting idle/pre-heating; first-layer filament order and pre-heat behaviour are automatic (`enable_pre_heating`).
- **Mixed nozzle diameters** (2.9.1 H3C, 2.9.2 H2D; P3C uses the same SwapTek system): assign e.g. 0.2 mm nozzle to details (text, dial) and 0.4/0.6 to the body; each diameter can print at its own layer height. Wiki: https://wiki.bambulab.com/en/h3c/manual/mixed-nozzle-size-printing. Supports' top/bottom Z distance editable in multi-diameter mode (2.9.2). Still maturing: support/wipe-tower size estimates can be off.
- On P3C, external AMS units feed only **PrintTool 1**.
- CLI-related errors you may hit: "Some filaments cannot be mapped to correct extruders for multi-extruder Printer", "Not support printing 2 or more TPU filaments", "Some filaments cannot be printed on the extruder mapped to".

---

## 5. Calibration tools (Calibration tab)

- **Flow Dynamics (Pressure Advance, K value)**: compensates for pressure lag at speed changes; fixes bulging corners and gaps. Auto mode (printer measures with sensors/lidar on X1/H2D/A1 etc.; P3C support for auto [unverified], P1 manual only) or manual (prints a PA line/pattern; pick the best line and enter Factor K). Results saved per filament/nozzle. Do it first. Expect ~10% jitter between runs.
- **Flow Rate (flow ratio)**: corrects over/under-extrusion. Auto (Micro-Lidar on supported printers) or manual: **Coarse** (80-120% in 5% steps) then **Fine** (91-100% in 1% steps); pick the smoothest top surface and enter the value. Not suitable for transparent/sparkle/highly reflective filaments in auto mode. Do flow dynamics before this.
- **Max Volumetric Speed**: prints a ramping-speed test; find the height where extrusion fails, compute mm³/s, set it (with margin) in the filament preset. Important for third-party filaments.
- **Temperature tower**: tower of blocks printed at stepped temperatures; pick the temperature with best surface/bridging/stringing; set in filament preset.
- **Retraction test** (in some versions) for stringing.
- Before calibrating, also run the printer's own on-device calibration (bed levelling, vibration compensation, motor noise, nozzle offset calibration for multi-tool printers) from the printer screen.

---

## 6. File formats and the 3MF project

### Import
- **3MF** (Bambu or generic; full projects with plates, settings, painting), **STL** (binary/ASCII), **OBJ** (with MTL colours -> colour mapping dialog), **STEP/STP** (CAD; tessellated on import with linear/angular deflection dialog; best for crisp curves), **AMF**, **SVG** (as emboss parts), **G-code** (view only, File > Import G-code / open .gcode), **.gcode.3mf** (sliced files, can be re-printed).
- On import Studio may ask about unit conversion (inches/metres) - restored in 2.9.2.

### Export
- Save project `.3mf`; **Export plate sliced file** `.gcode.3mf`; Export G-code; Export STL/OBJ (all objects or per object); export generic 3MF; export preset bundles (`.bbscfg` / `.bbsflmt`) [unverified file extensions].

### 3MF structure (ZIP container)
```
[Content_Types].xml
_rels/.rels
3D/3dmodel.model              # main 3MF model XML (build items, components)
3D/Objects/object_N.model     # mesh data per object (Bambu-specific production extension)
3D/_rels/3dmodel.model.rels
Metadata/project_settings.config  # JSON: the full printer+process+filament config of the project
Metadata/model_settings.config    # XML: per-object/part names, extruder assignments, per-object setting overrides, plates (plater_id, objects per plate)
Metadata/slice_info.config        # XML: per-plate slice results (time, weight, filaments used) — present in sliced files
Metadata/plate_N.gcode            # sliced G-code per plate (in .gcode.3mf)
Metadata/plate_N.gcode.md5
Metadata/plate_N.png, plate_N_small.png, top_N.png, pick_N.png  # thumbnails/pick images
Metadata/plate_N.json             # per-plate info (bbox, filament ids, nozzle) [newer versions]
Metadata/filament_sequence.json
Metadata/cut_information.xml      # cut-tool connector info
Metadata/custom_gcode_per_layer.xml  # pauses / colour changes inserted on the layer slider
Auxiliaries/                      # project pictures, BOM, notes (Project tab)
```
Colour painting is stored per triangle in the object model (`paint_color` attributes); supports/seam painting similarly (`paint_supports`, `paint_seam`). A "sliced file" (`*.gcode.3mf`) is what gets sent to the printer.

---

## 7. Command-line interface (headless slicing)

### Binary on macOS
```bash
BS=/Applications/BambuStudio.app/Contents/MacOS/BambuStudio
"$BS" --help
```
Same executable as the GUI; passing slicing options runs it headless and it exits. (Older docs call it `bambu-studio`.)

### Documented options (GitHub wiki "Command Line Usage") [verified]
Usage: `bambu-studio [ OPTIONS ] [ file.3mf/file.stl ... ]`

| Option | Meaning |
|---|---|
| `--debug level` | Log level 0:fatal 1:error 2:warning 3:info 4:debug 5:trace |
| `--load-filaments "f1.json;f2.json;..."` | Filament settings per filament slot. Must be **full** configs (not the inheriting stubs in `resources/profiles/BBL/filament`). Count must not exceed filaments used in the 3MF. Empty entries keep the 3MF's setting for that slot. |
| `--load-settings "machine.json;process.json"` | Up to 1 machine + 1 process setting, full configs. |
| `--outputdir dir` | Output directory for exported files. |
| `--arrange option` | 0 disable, 1 enable, other = auto. |
| `--orient` | Auto-orient (source: int option, 0 disable / 1 enable / others auto). |
| `--scale factor` | Scale by float factor. |
| `--export-3mf filename.3mf` | Export project as 3MF (when slicing, this is the sliced `.gcode.3mf`-style project containing `Metadata/plate_N.gcode`). |
| `--export-settings settings.json` | Export settings to a file. |
| `--export-slicedata dir` / `--load-slicedata dir` | Export / load cached slicing data. |
| `--help`, `-h` | Help. |
| `--info` | Print model information. |
| `--pipe pipename` | Send progress to a named pipe. |
| `--slice plate_index` | 0 = all plates, i = plate i. |
| `--uptodate` | Update 3MF config values to the latest automatically. |

**Settings priority**: (1) command-line `--key=value` (highest), e.g. `--curr-bed-type="Cool Plate"`; (2) `--load-settings` / `--load-filaments`; (3) values stored in the 3MF (lowest).

### Real examples from the wiki [verified, verbatim]
```bash
# 1) Slice 3mf directly with the settings stored in it; all plates
./bambu-studio --slice 0 --debug 2 --export-3mf output.3mf test_data/moon.3mf

# 2) Slice plate 2 of a 3mf, overriding printer/process and filaments 1,3,4 (2 and 5 kept from the 3mf)
./bambu-studio --curr-bed-type "Cool Plate" --load-settings "test_data/machine.json;test_data/process.json" --load-filaments "filament1.json;;filament3.json;filament4;;" --slice 2 --debug 2 --export-3mf output.3mf test_data/moon.3mf

# 3) Slice STLs with settings from the command line; orient and arrange first
./bambu-studio --orient --arrange 1 --load-settings "test_data/machine.json;test_data/process.json" --load-filaments "test_data/filament.json" --slice 2 --debug 2 --export-3mf output.3mf test_data/boat.stl
```
Example full config files are linked from the wiki page (`machine.json`, `process.json`, `filament.json` attachments).

### Additional options present in the source (`src/libslic3r/PrintConfig.cpp`, master, Dec 2026) [verified to exist; not in the wiki, behaviour less documented]
- Actions: `--export-stl`, `--export-stls dir`, `--export-png plate_index` (0 = all), `--camera-view angle` (0 Iso, 1 Top_Front, 2 Left, 3 Right, 10-12 Iso variants), `--min-save` (smaller 3MF), `--no-check` (skip validity checks such as G-code path conflicts), `--normative-check`, `--mtcpp count` (max triangles per plate), `--mstpp seconds` (max slicing time per plate), `--load-defaultfila`.
- Transform: `--repetitions count`, `--ensure-on-bed`, `--assemble`, `--convert-unit`, `--rotate deg` (Z), `--rotate-x`, `--rotate-y`.
- Misc: `--datadir dir` (use a separate config directory — good for scripts), `--skip-objects "3,5"`, `--clone-objects "1,3,1,10"`, `--load-filament-ids "1,2,3,1"` (filament per object), `--old-to-new-filament-map "1,2,3"`, `--load-assemble-list assemble_list.json`, `--import-positions positions.json`, `--load-custom-gcodes file.json`, `--allow-multicolor-oneplate`, `--allow-rotations`, `--avoid-extrusion-cali-region`, `--enable-timelapse`, `--skip-modified-gcodes`, `--switch-process` (pick matching-layer-height system process when the machine changes), `--skip-useless-pick`, `--allow-newer-file`, `--allow-mix-temp`, `--check-preset`, `--estimate-mode`, `--uptodate-settings`, `--uptodate-filaments`, `--downward-check`, `--downward-settings`, `--metadata-name`/`--metadata-value`, `--makerlab-name`/`--makerlab-version`.
- Any process/printer/filament config key can be overridden on the command line by its key with underscores turned into dashes, e.g. `--layer-height 0.16`, `--sparse-infill-density 15%`, `--wall-loops 3`, `--enable-support 1`, `--curr-bed-type "Textured PEI Plate"`. (Wiki shows `--curr-bed-type`; the key->flag mapping is the Slic3r convention [test before relying on it].)
- 2.9.2 note: the CLI wipe-tower rotation angle option is temporarily unsupported; a bug where the CLI wouldn't exit (waiting for the backup thread) was fixed.

### Output & error handling
- Writes `result.json` in `--outputdir` (or cwd) with `return_code`, `error_string`, `plate_index`, timings, `layer_height`, `wall_loops`, `sparse_infill_density`, per-plate info.
- Non-zero exit codes with messages such as: invalid parameters, input files not found, *"File list order ... make sure the 3mf in the first place"* (3MF must be first in the file list), preset file can't be parsed, printer not compatible with the 3mf/process, objects partly outside the bed, G-code path conflicts, filaments can't be mapped to extruders on multi-extruder printers, only one TPU supported, `post_process is not supported under CLI`.

### Recommended scripted workflow for the P3C on this Mac
1. **Easiest and most reliable**: build a *template project* in the GUI: select `Bambu Lab P3C 0.4 nozzle`, your process, your filaments per tool, plate type; save as `template.3mf`. The 3MF embeds the complete config in `Metadata/project_settings.config`.
2. To slice new models with those settings, export full configs once: in the GUI, or with `--export-settings`, producing flattened JSONs, then use `--load-settings` / `--load-filaments` (full configs required — the files in `~/Library/Application Support/BambuStudio/user/...` and `system/BBL/...` mostly contain only diffs with `inherits`, which the CLI does not resolve).
3. Example:
```bash
BS=/Applications/BambuStudio.app/Contents/MacOS/BambuStudio
OUT=$PWD/out; mkdir -p "$OUT"
"$BS" --debug 2 --datadir "$PWD/.bs-cli-data" \
  --orient 1 --arrange 1 \
  --load-settings "presets/p3c_machine_0.4.json;presets/p3c_0.20mm_standard.json" \
  --load-filaments "presets/pla_basic_p3c.json" \
  --slice 0 --outputdir "$OUT" --export-3mf part.gcode.3mf \
  models/part.stl
echo "exit=$?"; cat "$OUT/result.json"
```
4. Re-slice an existing project as-is: `"$BS" --slice 0 --outputdir out --export-3mf proj.gcode.3mf proj.3mf`
5. Check `result.json` / exit code; open the `.gcode.3mf` in Studio's Preview to eyeball before printing until the pipeline is trusted.

---

## 8. Sending prints: cloud, LAN, Developer Mode, Bambu Connect

- **Cloud mode (default)**: printer bound to Bambu account; Studio sends via cloud (or directly on LAN when on the same network). Works with Bambu Handy app, remote monitoring, MakerWorld. 2.9.2: if cloud send fails, Studio automatically falls back to a direct LAN connection.
- **LAN-only mode**: enabled on the printer screen (Settings > Network). No cloud; Studio connects with the printer **IP + access code** (shown on the printer). Handy app stops working; firmware updates then via SD/USB offline package or temporarily re-enabling cloud.
- **Authorization Control (Jan 2025 onward)**: new firmware (X1 Jan 2025; P1/A1 later in 2025, e.g. P-series 01.08.02.00) requires authorized clients for "critical" operations (start print, motion/temperature control) in both cloud and normal LAN mode. Monitoring (read-only MQTT status, camera in some cases) still works. Bambu Studio is authorized; third-party tools (OrcaSlicer direct send, Home Assistant controls, OctoPrint plugins) lost write access.
- **Bambu Connect**: Bambu's desktop bridge app (Win/macOS) that third-party slicers can hand a sliced `.gcode.3mf` to (via URL scheme / file import), which then sends it to the printer with authorization. OrcaSlicer declined to integrate it; workflow is export from Orca -> import in Connect. No 2026 changes to Bambu Connect were found in this research.
- **Developer Mode**: a toggle that appears only after enabling LAN-only mode. It restores the old open local behaviour: MQTT (TLS port 8883, user `bblp`, password = access code), FTPS (port 990, implicit TLS, for uploading `.gcode.3mf` to the printer's storage) and the camera stream are open with no authorization; the printer cannot connect to Bambu Cloud while enabled, and Bambu Connect does not work with it. Bambu says Developer Mode users take responsibility for security.
- **P3C status [unverified]**: no P3C-specific statement found. SimplyPrint lists the P3C as supported "in LAN-only mode" for most features, which implies the same LAN-only/Developer Mode scheme applies. Check the P3C network menu for the Developer Mode toggle.
- **For scripting prints from the Mac**, options in order of "officialness":
  1. Slice via CLI, then open the `.gcode.3mf` in Bambu Studio and press Print (manual, fully supported).
  2. Open the file with Bambu Connect (supported for third-party pipelines).
  3. LAN-only + Developer Mode: upload via FTPS and start via an MQTT `project_file` command (community-documented protocol; e.g. `bambulabs_api` / `bambu-connect` Python libs). Fully scriptable but you lose cloud/Handy.

---

## 9. Tips for good-looking prints and common pitfalls

**Quality**
- Use system presets for Bambu filaments first; tune only after printing a calibration cube or a known model.
- Run Flow Dynamics (K) per filament per nozzle, then Flow Rate for third-party filaments; set max volumetric speed conservatively.
- For show-quality outer surfaces: lower outer-wall speed/acceleration, 0.12-0.16 layers, Arachne walls, Aligned seam placed at a corner or painted to the back, or scarf seams on round parts.
- Top surfaces: monotonic top pattern, enough top layers (>= 5 at 0.2), ironing for flat tops (Archimedean pattern avoids centre marks).
- Orient so that the visible face isn't touching supports; use tree supports for organic models, and a **support interface material** on its own PrintTool for clean undersides.
- For tall/thin models: brim, slower speed, and maybe By object off.
- Use **Textured PEI** (P3C default); keep it clean (wash with dish soap; avoid touching).
- Multi-colour on the P3C: up to 5-7 colours with essentially no purge; reserve one tool for support/interface; put the lightest colours on dedicated tools rather than AMS-fed ones to avoid flushing.
- Use the text/emboss tool as a **part with a different filament** for crisp multi-colour lettering, or colour-paint with smart fill on flat faces.
- Use 0.2 mm nozzle (with mixed-nozzle mode) for fine text/details and 0.4/0.6 for bodies.

**Pitfalls**
- Using a P1/X1 profile or 3MF for the P3C: switch printer and let Studio convert; check plate type (Cool / Smooth PEI / 3D Effect plates are not supported in the P3C profile).
- Max volumetric speed too high -> under-extrusion and clogs (silk, TPU, PETG especially).
- Only one TPU filament per print is supported (`CLI_ONLY_ONE_TPU_SUPPORTED`); use the TPU285 PrintTool for flexible parts.
- Mixing filaments with very different temperatures (PLA + PC) is blocked unless explicitly allowed.
- Objects too close to the prime tower or plate edge -> path conflict errors; leave clearance.
- Beta-version 3MFs can't be uploaded to MakerWorld and may not open in older versions; the CLI refuses newer 3MFs unless `--allow-newer-file`.
- CLI: 3MF must be first in the input list; preset JSONs must be *full* configs; post-processing scripts don't run in CLI.
- macOS 26/27 users have reported Device-tab lag and network-plugin issues (fixed builds noted in 2.8.4); keep Studio and the network plugin up to date.
- P3C drying module: connect the drying power adapter before starting drying (2.9.2 known issue).
- LAN-only mode disables Handy and cloud firmware updates; plan updates via SD card or temporary cloud re-enable.

---

## Sources
- GitHub releases: https://github.com/bambulab/BambuStudio/releases (2.9.2.65 — 2026-12-08; 2.9.2 — 2026-11-24; 2.9.1 — 2026-11-03); API: https://api.github.com/repos/bambulab/BambuStudio/releases
- GitHub wiki, Command Line Usage: https://github.com/bambulab/BambuStudio/wiki/Command-Line-Usage (raw: https://raw.githubusercontent.com/wiki/bambulab/BambuStudio/Command-Line-Usage.md)
- CLI option definitions: https://github.com/bambulab/BambuStudio/blob/master/src/libslic3r/PrintConfig.cpp ; CLI error codes/result.json: https://github.com/bambulab/BambuStudio/blob/master/src/BambuStudio.cpp
- P3C profiles: https://github.com/bambulab/BambuStudio/blob/master/resources/profiles/BBL.json and https://github.com/bambulab/BambuStudio/tree/master/resources/profiles/BBL/machine (`Bambu Lab P3C.json`, `Bambu Lab P3C 0.4 nozzle.json`)
- Download page: https://bambulab.com/en/download/studio
- Mixed nozzle size printing (H3C wiki): https://wiki.bambulab.com/en/h3c/manual/mixed-nozzle-size-printing
- Calibration wiki: https://wiki.bambulab.com/en/software/bambu-studio/calibration_pa , https://wiki.bambulab.com/en/software/bambu-studio/calibration_flow_rate , https://wiki.bambulab.com/en/bambu-studio/Calibration
- Ironing wiki: https://wiki.bambulab.com/en/software/bambu-studio/parameter/ironing
- Third-party integration / Developer Mode: https://wiki.bambulab.com/en/software/third-party-integration , https://wiki.bambulab.com/en/knowledge-sharing/enable-developer-mode
- Bambu blog: https://blog.bambulab.com/firmware-update-introducing-new-authorization-control-system-2 , https://blog.bambulab.com/updates-and-third-party-integration-with-bambu-connect
- SimplyPrint LAN-only/Developer Mode: https://help.simplyprint.io/en/article/bambu-lab-lan-only-mode-and-developer-mode-how-to-enable-xa0hch/ ; firmware in LAN mode: https://help.simplyprint.io/en/article/how-to-update-bambu-lab-firmware-in-lan-only-mode-jsw77c/ ; P3C compatibility: https://simplyprint.io/compatibility/bambu-lab-p3c
- Coverage: https://www.tomshardware.com/3d-printing/bambu-lab-security-update-will-remove-orcaslicers-access , https://www.tomshardware.com/3d-printing/bambu-lab-removes-third-party-app-support-for-p-and-a-series-3d-printers , https://all3dp.com/4/bambu-labs-controversial-authorization-control-hits-budget-3d-printers/
- P3C hardware: https://all3dp.com/4/bambu-lab-launches-the-p3c-the-bambu-lab-toolchanger-most-of-you-will-actually-buy/ , https://bambuhub.net/printers/p3c , https://neowin.net/news/bambu-lab-p3c-3d-printer-promises-near-h3c-features-at-half-price , https://www.dynamism.com/bambu-lab/bambu-lab-p3c-3d-printer.html , https://slice-lab.com/en/guide-bambu-p3c
- macOS install guides: https://www.obico.io/blog/bambu-studio-install-setup-guide/ , https://printago.io/guides/bambu-studio-download
