# Bambu Lab P3C + Bambu Studio: Knowledge Base

*Compiled 2026-12-16 from Bambu Lab's official P3C wiki, the Bambu Studio GitHub repository and wiki, community control projects (OpenBambuAPI, ha-bambulab, bambulabs_api), and published reviews.*

This file holds everything learned in the research. Part 0 is a summary to read first. Parts 1–3 are the full detailed references, and each one ends with its own source list. Downloaded raw documentation (official wiki pages, CLI docs, the P3C slicer profile, and the MQTT protocol docs) is in [`Documentation/`](Documentation/README.md).

Confidence markers used throughout: **[Official]** or **[verified]** = from Bambu Lab sources or source code; **[3rd-party]** = reviews and community; **UNVERIFIED** / **CONFLICT** = still needs checking on the real printer.

---

## Part 0: Executive summary

### The printer
| Item | Value |
|---|---|
| Launched | 24 Nov 2026. $1,149 / €1,149 (the H3C is $2,499) |
| Type | Enclosed CoreXY with the **SwapTek** tool changer |
| Build volume | 256 × 256 × 260 mm |
| Max temps | Nozzle 300 °C, bed 110 °C. **No active chamber heater** (it warms passively to about 45–50 °C) |
| Speed | Up to 1,400 mm/s, 25,000 mm/s² |
| Tools | 7 docks with **5 PrintTools included**. Each tool has its own heater, filament path, and a 0.4 mm hardened-steel nozzle (0.2/0.6/0.8 available) |
| Tool swap | About 6 s, with very little purge (Bambu claims 0.038 g per change; a reviewer measured about 50 mg) plus a small prime tower |
| Filament unit | **AMS 3P** holds 7 spools. Loading is **manual push-in** (reviewers' top complaint). The optional dryer covers only slots 2 and 4, up to 75 °C |
| Max colours | 22 = 6 dedicated tools + 16 slots from 4 external AMS units chained onto Tool 1. The 16 AMS slots purge like a normal AMS |
| Plates | Textured PEI is the default. Cool, Smooth PEI/High Temp and 3D Effect plates are unsupported in the profile |
| Network | **Wi-Fi 6 only, no Ethernet.** Cloud, LAN-only and USB all work |
| Weight / size | 26.5 kg. 93.5 cm tall with the AMS 3P on top, and it needs about 1.2 m of height to open the lid |

**Best materials:** PLA, PETG, TPU (excellent; a 2.85 mm TPU-only PrintTool sold separately goes down to 75A). ASA and ABS print, but without a heated chamber. Avoid high-temperature engineering filaments. **CONFLICT:** the wiki allows PPA-CF from an external spool, while reviewers say PPA is ruled out.

**Compared with the H3C, it lacks:** a 350 °C nozzle, a heated chamber, auto-loading, a built-in dryer, the toolhead camera and vision calibration, and some tool docks. It also has a smaller build volume.

**Known issues:** launch firmware 01.01.00.00 can show a false *"Filament extrusion failed"* error; tap **Retry** and keep pushing the filament by hand. Loose purge wiper: there is a wiki troubleshooting page for it. **CONFLICT:** one FAQ answer mentions a 65 °C heated chamber, probably text copied from the H3C FAQ.

### Bambu Studio
- **Minimum version for the P3C: 2.9.2** (24 Nov 2026). The latest is **2.9.2.65** (8 Dec 2026, bug fixes only).
- **Presets:** printer `Bambu Lab P3C 0.4 nozzle` (also 0.2, 0.6, 0.8), process `0.20mm Standard @BBL P3C`, filament `Bambu PLA Basic @BBL P3C`.
- **Profile limits:** maximum 7 tools; only **one TPU filament per print**.
- **Known 2.9.2 issue:** the drying module may not respond unless the drying adapter is plugged in.
- **Headless slicing on macOS:** `/Applications/BambuStudio.app/Contents/MacOS/BambuStudio`
  ```bash
  BambuStudio --slice 0 --outputdir out/ \
    --load-settings "machine.json;process.json" --load-filaments "f1.json;;f3.json" \
    --orient 1 --arrange 1 --export-3mf out.3mf model.stl
  ```
  - **Override order:** CLI `--key=value` beats loaded JSON files, which beat settings stored in the 3MF.
  - **Preset JSONs must be full configs**, not partial ones that inherit from a base preset.
  - **Put the 3MF first** in the file list.
  - **Result:** each run writes `result.json` with `return_code` and `error_string`.
  - **Easiest route:** save a P3C template 3MF in the app, then slice it from scripts.

### Controlling the printer from the Mac
- **What's required:** LAN Only mode **and** Developer Mode. Without them, third-party tools can only read status. Both are in Settings > WLAN on the printer.
  - **Developer Mode on the P3C:** likely present, but Bambu hasn't confirmed it. Check for the toggle on the printer.
  - **Trade-off:** no Bambu Cloud and no remote access through the Bambu Handy app. Bambu Studio still works over the LAN.
- **MQTT:** port 8883 over TLS, user `bblp`, password = the 8-character LAN access code. Publish to `device/{serial}/request` and subscribe to `device/{serial}/report`. **Always include `sequence_id`** (plus `param` where documented): without them, pause/resume/stop are silently ignored on newer firmware.
- **Files:** implicit FTPS on port 990.
- **Camera:** `rtsps://<ip>:322/streaming/live/1`, which needs LAN Only Liveview turned on.
- **Best references:** OpenBambuAPI for the protocol; ha-bambulab / pybambu v3.0.0 or later (Dec 2026) for P3C support. The P3C starts prints with `url: "ftp:///<file>"`.
- **Multi-material prints:** start them from Bambu Studio. The P3C's `ams_mapping` for scripted jobs is undocumented.
- **Safety:** never forward ports 8883, 990 or 322 to the internet; never share the access code; don't start prints when nobody is watching the printer.

### Information to collect from the printer
The printer's IP (reserve it on the router), its serial number, the LAN access code, its firmware version, and whether the Developer Mode toggle exists.

### This Mac
A current Mac that has already been used for 3D printing on another project. Python 3 is installed through Homebrew. Check that Bambu Studio is 2.9.2 or later, since earlier versions don't know the P3C.

---



---

<!-- Part 1: full copy of Documentation/P3C-printer-reference.md -->

**Part 1** (also kept separately as `Documentation/P3C-printer-reference.md`)

# Bambu Lab P3C: Printer Reference

Compiled 2026-12-16 from the official Bambu Lab Wiki (P3C section), the official launch post and press release, Bambu Studio release notes, and third-party reviews. The P3C launched on 2026-11-24, so details may still change through firmware updates.

**Labels used in this document**

- **[Official]**: from Bambu Lab (the wiki, the forum launch post, the press release, or the Bambu Studio GitHub release notes).
- **[3rd-party]**: from a reviewer or retailer.
- **[UNCERTAIN]** or **[CONFLICT]**: sources disagree, or the information is unverified.

Nothing in this document is filled in from memory of other Bambu models. When a wiki page is an H3C page that the P3C wiki links to as applying to the P3C, it is marked "(shared H3C/P3C page)".

---

## 1. At a glance

| Item | Value | Source |
|---|---|---|
| Type | Enclosed CoreXY FFF printer with the SwapTek automatic tool changer | Official |
| Tool docks | 7 (5 x 1.75 mm PrintTools with 0.4 mm hardened-steel hotends included, 2 open) | Official |
| Build volume | 256 x 256 x 260 mm | Official |
| Max nozzle / bed temp | 300 °C / 110 °C | Official |
| Chamber heating | **None** (passive only: heat from the bed and hotend, plus air recirculation) | Official |
| Max speed / accel | 1,400 mm/s / 25,000 mm/s² | Official |
| Filament system | AMS 3P (7 spools, sealed, mounted on top, **manual loading**, no dryer as standard) | Official |
| Max colours | 7 with AMS 3P and 2 extra PrintTools. 20 with the stock 5 tools plus 4 external AMS. 22 with 7 tools plus 4 external AMS | Official |
| Connectivity | Wi-Fi 6 only (**no Ethernet**), cloud or LAN-only mode, USB drive | Official |
| Launch price (US) | $1,149 for the P3C Combo (printer, AMS 3P, 5 PrintTools), excluding tax | Official press release |
| Launch firmware | 01.01.00.00 (2026-11-24) | Official |
| Minimum Bambu Studio | **2.9.2** (v02.09.02.62, released 2026-11-24). The latest is 2.9.2.65 (2026-12-08) | Official (GitHub) |

---

## 2. Full specifications

### 2.1 Dimensions and weight [Official, P3C FAQ]

| Item | Value |
|---|---|
| P3C body | 413 x 538 x 540 mm |
| AMS 3P | 405 x 505 x 425 mm |
| Assembled (P3C with AMS 3P on top) | 413 x 538 x 935 mm |
| Package: P3C / AMS 3P | 510 x 565 x 625 mm (24.3 kg) / 460 x 555 x 485 mm (8.51 kg) |
| Net weight | 26.5 kg including the AMS 3P (AMS 3P alone is 6.6 kg per MatterHackers [3rd-party]) |
| Recommended operating space | **513 x 960 x 1212 mm** (front 322 mm for the door, sides 50 mm, rear 100 mm, top 277 mm for the AMS lid) |
| With Bambu Station | 513 x 960 x 1800 mm |
| With E1 Air Purifier | 750 x 960 x 1212 mm (or 750 x 960 x 1800 mm with the Station as well) |
| Foot spacing (centres) | 360.8 mm (W) x 415 mm (L). Anti-vibration feet are standard |

Bambu recommends placing it on the floor or on a low, stable surface. Reviewers (Tom's Hardware, giga.de, FauxHammer) all describe it as **very tall**.

### 2.2 Motion system [Official]

- CoreXY with two XY stepper motors. X and Y move on metal linear rods.
- Z: 3 lead screws and 3 guide rods, all driven by **one Z motor through a belt**. The Z belt is auto-tensioned by a spring from the factory.
- Belts: X/Y are 1.5 GT and Z is 2 GT.
- Max toolhead speed is 1,400 mm/s and max acceleration is 25,000 mm/s².
- Max hotend flow is 40 mm³/s, measured with ABS at 280 °C [MatterHackers and CGMagazine, quoting Bambu's spec].
- CNC Kitchen found single-material printing about 10% faster than on an H2D or P2S. Prints took about 5% longer than the slicer estimate [3rd-party, via slice-lab.com and stack-archive].

### 2.3 Temperatures [Official]

- Nozzle: up to 300 °C.
- Heatbed: up to 110 °C. Bambu's guidance is 35–45 °C for PLA on a Cool Plate and 100–110 °C for ABS/PC.
- Chamber: **not actively heated**. The rear "adaptive airflow" unit switches between:
  - **Cooling mode**: filtered exhaust to the outside. Used for PLA, PETG, and TPU.
  - **Heating mode**: internal recirculation through the filter, so the chamber warms from the bed and hotend. Used for ABS, ASA, PC, and PA.
- Measured passive chamber temperature: 45–50 °C after about 1 hour printing ASA [3rd-party, CNC Kitchen via slice-lab.com and stack-archive].
- **[CONFLICT]** One answer in the P3C FAQ mentions a "chamber temperature of 65 °C" and "enabling chamber temperature heating". The same FAQ, the cooling-fan page, and the H3C comparison all say plainly that the P3C has **no** active chamber heating. 65 °C is the H3C's active chamber spec, so that text was most likely copied from the H3C FAQ. Treat the P3C as a passive chamber.
- Operating environment: 10–30 °C ambient, humidity below 85%.

### 2.4 Extruder, hotends, and nozzles [Official]

- **FlexFeed extruder**: a brushless servo (PMSM) motor with a planetary gearbox and hardened-steel gear. A motor-driven cam actively opens and closes the idler, so it can grip filament on demand and adjust its clamp for 1.75 mm or 2.85 mm filament.
- The driven gear has a motion sensor, which is how **air-printing detection** works. Closed-loop **extrusion-resistance detection** comes from the servo.
- **Hotend**: the heater, NTC sensor, and silicone sock are built in. It plugs into the PrintTool base and is held by **3 screws**. The hotend cannot be disassembled further, apart from the silicone sock.
- **Nozzles**: all are **hardened steel, HRC 55+**, rated for CF, GF, and glow filaments.

| Hotend type | Sizes |
|---|---|
| 1.75 mm Standard Flow | 0.2 / 0.4 / 0.6 / 0.8 mm |
| 1.75 mm High Flow | 0.4 / 0.6 / 0.8 mm (no 0.2 mm) |
| 2.85 mm TPU hotend ("TPU285") | 0.4 / 0.6 / 0.8 mm (TPU only, no 0.2 mm) |

- Firmware 01.01.00.00 added support for a **high-flow tungsten-carbide hotend**.
- After replacing a hotend you can reset its print-time and tool-change counters from the screen.

### 2.5 PrintTools [Official]

- PrintTool Assembly = PrintTool Base + hotend + FEP tube.
- **The 1.75 mm and 2.85 mm bases and hotends are NOT interchangeable.** To print 2.85 mm TPU you must buy a complete 2.85 mm PrintTool; a 2.85 mm hotend alone is not enough.
- Each PrintTool has:
  - its own cutter actuator (blade)
  - a FeedView window, so you can see filament entering the hotend
  - an indicator LED: white means ambient temperature or normal, solid orange means hot, pulsing orange means heating, flashing red means error, off means detached
  - Hall magnets for dock presence, toolhead lock, and dock calibration
  - its own power and data connection
- P3C PrintTools use a **350 mm** FEP tube, against 415 mm on the H3C. The complete assemblies are therefore not interchangeable, but the bases and hotends are. An H3C PrintTool works if you cut its tube to 350 mm.
- The PrintTool number is defined by the cable port it is plugged into.
- **Every bundle ships with only 5 PrintTools pre-installed.** Extra tools come in separate packaging, and you install them yourself.

### 2.6 Build plate [Official]

- Ships with the Bambu Textured PEI Plate (P3C version, double-sided, pre-installed). The heatbed printable area is 256 x 256 mm.
- Other 256 mm plates work, with caveats:
  - P2S/X2D (2nd-gen) textured PEI and Engineering plates work, but plate-type detection may occasionally misread them.
  - X1/P1/A1 (1st-gen) plates and non-P3C Cool Plate SuperTack plates work only if you **turn off "Build Plate Type Detection"**.
  - A P3C-specific Cool Plate SuperTack is sold.

### 2.7 Sensors and AI features [Official unless noted]

- **Eddy-current sensor** in the toolhead, used for bed levelling and homing.
- **Nozzle offset calibration sensor** behind the heatbed, used for tool-to-tool XY offsets.
- Dock-alignment Hall sensor, tool reader, filament cut detection, and **nozzle clumping detection sensor**.
- Extruder resistance detection and air-printing detection (each can be toggled).
- PrintTool filament Hall sensors, door sensor, rack position sensor, and chamber temperature sensor.
- Power-loss recovery, and auto-recovery from step loss.
- Live-view camera AI:
  - spaghetti detection
  - purge-chute pile-up detection
  - nozzle clumping detection
  - build-plate type and alignment detection
  - foreign-object detection on the plate before printing
- **No toolhead camera**, so there is **no vision-based motion-accuracy calibration** and no Vision Encoder support.
- Optional **BirdsEye** top camera, used for CraftTool photo alignment. "BirdsEye-enhanced AI monitoring" is planned for H1 2027.

### 2.8 Cameras, display, and storage [Official]

- Live-view camera: 1920 x 1080 at 30 fps, with chamber LEDs.
- Optional BirdsEye camera: 1632 x 1224 at 30 fps in 3D monitoring mode, and 3264 x 2448 at 10 fps in 2D top-down mode. It is not interchangeable with the H3C BirdsEye because the cable length differs.
- Screen: 5-inch, 854 x 480 touchscreen, mounted on a hinge.
- Storage:
  - 64 GB eMMC built in.
  - One USB drive port, FAT32 or exFAT; 32–64 GB recommended; no hubs.
  - Without a USB drive, timelapse still records to internal storage, but "video recording" cannot start and logs can only be uploaded via Handy.

### 2.9 Connectivity [Official]

- **Wi-Fi 6 only.** Bambuhub [3rd-party] says it covers 2.4 and 5 GHz.
- **No Ethernet, no hardware network kill switch, no 802.1X.**
- Modes:
  - Bambu Cloud, through Bambu Studio and Bambu Handy.
  - **LAN Only** mode (Settings > LAN Only). The printer is then reachable only on the local network; live view and data sharing still work on the LAN.
  - Printing from a USB drive.
- Third-party tools: SimplyPrint lists the P3C as compatible via its SimplyPrint Client in LAN mode, but notes that support is "expected based on H3C", not confirmed [3rd-party].
- **[UNCERTAIN]** An older Bambu Handy wiki page states that Handy does not support LAN mode and needs the internet. No P3C-specific statement was found.

### 2.10 Power [Official]

| Item | Value |
|---|---|
| Input | 200–240 VAC or 100–120 VAC, 50/60 Hz (separate high- and low-voltage versions) |
| Max power | 1200 W at 220 V / 1000 W at 110 V |
| Low Power Mode | 950 W max (bed heats more slowly) |
| Printing PLA (steady state) | about 210 W |
| Standby | 11.7–12.7 W |

Measured by CNC Kitchen [3rd-party]: about 16 W idle, 90 W TPU, 140 W PLA, 185 W PETG, 210 W ASA, and 250 W with the bed at maximum.

### 2.11 Noise [Official, measured 1 m in front of the printer, 30 dB(A) background]

| Mode | Noise |
|---|---|
| Benchy, standard mode | 43.65 dBA |
| Benchy, silent mode | 40.16 dBA |
| Built-in speed Benchy | 44.88 dBA |
| Built-in multicolour Benchy | 43.93 dBA |

### 2.12 Air filtration

- H11 HEPA, activated carbon, and a particulate/VOC filter at the rear left inside the chamber. Replace it every **1,440 print hours (about 60 days)** [Official].
- CNC Kitchen notes that H11 is "not true HEPA" (about 95% capture) and could still smell styrene from ASA until the E1 purifier was added [3rd-party].
- The **E1 Air Purifier** integrates with the printer and starts automatically when a print starts. Its hose adapter may need to be 3D-printed [3rd-party].
- A Smoke Purifier also works but must be switched on manually [Official].

---

## 3. SwapTek tool changer

### 3.1 How it works [Official]

- The **SwapTek Rack** is at the front of the chamber and holds 7 docks. A lift motor moves it vertically, and a sensor confirms its height.
  - While printing, the rack sits in a **raised standby position** so you can see the print.
  - For a tool change, it **lowers to the working position**. The toolhead returns the current tool and unlocks it, the rack takes it, and the toolhead then picks up the next tool.
  - Because the rack retracts, the filament tubes stay out of the way, which reduces vibration from tubes bumping the gantry.
- **ToolLock**: a motor-driven spring plate on the toolhead engages two pin holes on the PrintTool, together with a tapered alignment slot.
- **Active pre-heat**: the firmware reads ahead in the G-code and heats the next tool while it is still docked. Contact-type temperature sensing keeps the docked tool's temperature accurate.
- Each dock has a **flow-blocker pad** under the nozzle to stop oozing. Do not remove it.
- A **PrintTool cooling fan** on the rack cools the cold ends of docked, pre-heated tools to prevent heat creep.

### 3.2 Speed [CONFLICT, but the figures mostly agree once you read them closely]

- The official forum post says the switch itself takes **3.4 s**, with printing resuming in **about 6 s** thanks to active pre-heat. The press release and store say "as little as 6 seconds".
- CNC Kitchen measured **6–7 s** from the end of one print move to the start of the next, including wipe, park, and prime [3rd-party].
- FauxHammer and giga.de agree with "under 6 s" [3rd-party].

### 3.3 Purge and waste

- There is **no colour-flush purge between tools**, because each tool keeps its own filament loaded. After a swap the printer extrudes only a small amount on a **prime/wipe tower** to restore nozzle pressure [Official].
- Bambu claims **about 0.038 g per change** [Official, quoted by bambuhub.net and slice-lab.com]. CNC Kitchen measured about 15 mm of filament (about 50 mg) per change [3rd-party]. **[CONFLICT: the two numbers differ.]**
- Turning off the prime tower caused holes where extrusion restarts. On one long print, the tower fell over [3rd-party, CNC Kitchen].
- CGMagazine found that a week of printing produced less than a handful of waste, against a box of waste on an H2S. giga.de says purge towers are sometimes larger than small models [3rd-party].
- Initial loading does purge old filament through the **purge wiper**, which empties into a **purge chute at the rear right** (FauxHammer notes the chute is on the opposite side from earlier Bambu printers).
- **Colours beyond the tool count** (external AMS units on Tool 1) share one filament path, so they need **traditional purging** and produce more waste [Official].
- Bambu Studio 2.9.2 raised the manual flush-volume limit to 2000 mm³, still capped by firmware.
- AI can detect **purge-chute pile-up** and pause the print.

### 3.4 CraftTools (2D) [Official]

- CutTool (45° fine-point blade, with Deboss and Foil Transfer tips), DrawTool (8 water-based colour pens), and CraftTool Base. All mount in a dock like a PrintTool.
- Working area is 230 x 230 mm (H3C: 300 x 300 mm). Max cut thickness is 0.5 mm. You need the P3C Cutting Platform, which differs from the H3C's.
- Drawing and cutting can be combined in one job, but **2D and 3D cannot be mixed in the same job**.
- **No laser** on the P3C.
- Suggested slots: CutTool in 1 and DrawTool in 7, so you don't have to remove the AMS chamber.
- None of this is included as standard; you buy the CraftTool Upgrade Kit or the individual kits.

### 3.5 Mixed nozzle sizes and mixed materials

- You can mix 0.2, 0.4, 0.6, and 0.8 mm nozzles in one print. In Bambu Studio, switch to **Multi-Nozzle (multi-diameter) mode**; nozzles are then assigned through filament assignment, colour painting, height-range modifiers, or per-part settings [Official].
- Each nozzle diameter can have its own layer height, but only proportionally: **Layer height = preset layer height x nozzle diameter / 0.4**. For example, with a 0.12 mm preset you get 0.06 / 0.12 / 0.18 / 0.24 mm for the four sizes.
  - Keep the first-layer height equal to the regular layer height, or the thicker nozzles will get a lower first layer than expected.
- Areas for fine nozzles must be chosen manually; automatic detail detection is not supported [Official].
- Known issue in Studio 2.9.2: in some combinations, the estimated support and wipe-tower sizes for multi-diameter prints differ from the real result [Official].

---

## 4. AMS 3P and AMS compatibility

### 4.1 AMS 3P (included) [Official]

- 7 spool slots in a **sealed chamber** on top of the printer. It **cannot be placed beside the printer**, because the feed-path parts and PrintTool tubes run through it.
- Each slot feeds its **own dedicated PrintTool**: slot N feeds tool N.
- Powered by the printer over a Bambu Bus 6-pin cable. There is no high- or low-voltage version.
- An **RFID reader** identifies Bambu filament **without inserting it**. For third-party filament you edit the slot manually.
- Humidity and temperature readout. 4 desiccant packs are included.
- **No motorised feeding.** You push each filament by hand through the **feeding funnels** when the screen prompts you (details in section 6.3). Once loaded, filament stays in its tool and feeds automatically during printing. Unloading cuts the filament, and you then wind about half a metre back onto the spool by hand.
- **Bypass feed ports** next to slots **1, 3, 4, 5, and 7** are for TPU only. Slots 2 and 6 have none.
- **Optional Filament Dryer** (about €159.90 or $159.90 [3rd-party]):
  - Covers **slots 2 and 4 only**, up to **75 °C**, and works while printing.
  - Needs its own **24 V DC adapter**, which is included in the kit. The AMS 2 Pro adapter also fits the dryer, but not the other way round.
  - **Remove the sticker over the AMS chamber intake holes before installing it, or the dryer can overheat.**
  - Keep the Dry Box Covers closed while drying.
  - Max drying time is 72 h (firmware 01.01.00.00).
- **Auto-refill** works when two loaded spools match on brand, type, and colour and sit on the same kind of PrintTool. Since 01.01.00.00 you can also edit refill groups manually, for example PLA Basic refilling with PLA Matte.
- Spools up to about 1 kg fit [3rd-party, Tom's Hardware]. Swollen TPU spools may rub.

### 4.2 External AMS units and the 22-colour claim [Official]

- Supported external units: **AMS (Gen 1), AMS 2 Pro, and AMS HT**. Up to **4** can be daisy-chained, all feeding **PrintTool No. 1** through the P3C-specific **External AMS Filament Buffer**.
  - The buffer looks like the P2S buffer but is **not interchangeable** with it.
  - You also need a 6-pin cable per AMS, a **4-in-1 PTFE Adapter II** if you connect more than 2 AMS units, and PTFE tubes (about 460 mm, 70 mm, and 700–1100 mm).
- **How the numbers add up**:
  - AMS 3P alone gives 7 colours, but only with 2 extra PrintTools. Stock, it gives 5.
  - With 4 external four-slot AMS units: tools 2–7 (6 dedicated colours) plus 16 shared on Tool 1 makes **22**.
  - With the stock 5 tools it is **20**.
  - This assumes four-slot units. An AMS HT has 1 slot, so a chain that includes HT units gives fewer colours.
  - The forum launch post says "22 filament spools", and the FAQ and press release say "22 colours".
- External AMS units **load automatically** (they are motorised). Only the AMS 3P slots need manual loading.
- External units must be powered separately for drying: the AMS 2 Pro needs its adapter, and the AMS HT needs its power cable. The P3C cannot power AMS 2 Pro drying itself.
- You can run the P3C with only Gen 1/Gen 2 AMS units and no AMS 3P in the feed path. You must still install the AMS 3P physically, because the tool control board and PrintTool tubes come packaged with it.
- AMS IDs follow cable order: AMS-A, AMS-B, and so on, with HT units numbered HT-A onwards. To reorder, go to Settings > AMS Options > Rescan AMS.

---

## 5. Filaments

### 5.1 Officially listed

- PLA, PETG, PCTG, TPU, PVA, BVOH, ABS, ASA, PA, PC, and PET, plus CF/GF-filled versions [Official spec / MatterHackers].
- Bambu's own steer is that the P3C suits PLA, PETG, and TPU best, since they need no heated chamber [3rd-party summary of Bambu guidance].

### 5.2 Hotend compatibility highlights [Official, Filament Compatibility Guide]

- **0.2 mm**: not compatible with CF/GF, Marble, Sparkle, Glow, Wood, Aero, TPU, PVA, or ABS/PA supports. Galaxy and Translucent are "not recommended".
- **Silk PLA and Aero**: use 0.4 mm. 0.6 and 0.8 mm are "not recommended".
- **CF/GF materials** (PLA-CF, PETG-CF, ASA-CF, PA6-CF/GF, PAHT-CF, PET-CF, PPA-CF): fine on Standard 0.4–0.8 mm. On the **High-Flow 0.4** they are "not recommended".
- **PPS-CF: not compatible with any hotend.**
- **PPA-CF**: listed as compatible on Standard 0.4–0.8 mm, but only from an **external spool**; it is not compatible with the feeding funnel.
  - **[CONFLICT]** SimplyPrint and stack-archive/CNC Kitchen say PPA and PPS are ruled out by the 300 °C limit and the passive chamber. The wiki allows PPA-CF from an external spool but not PPS-CF. Slice-lab recommends the H3C for PPA/PPS.
- **TPU**: 1.75 mm 95A, 90A, and 85A on Standard 0.4–0.8 mm (the High-Flow hotend is not recommended for 90A or 85A). 2.85 mm TPU (90A, 85A, 75A) only on the 2.85 mm PrintTool.
- **2.85 mm PrintTool**: TPU only. Studio has just 2 presets for it: Bambu TPU 75A (2.85) and Generic TPU (2.85). **Do not run rigid 2.85 mm filament through it.** TPU 75A only works on the H3C and P3C.
- CNC Kitchen printed 60A TPU on it [3rd-party].

### 5.3 Loading method [Official]

| Method | Use it for |
|---|---|
| AMS feeding funnel | Most PLA, PETG, ABS, ASA, PC, and CF/GF materials. "TPU for AMS" also works here |
| External spool | **Recommended for PLA Glow and brittle or rough fibre-filled filaments.** Required for PPA-CF. Uses a PTFE tube of about 450 mm, a spool-holder connector shared with the P2S, and a spool holder printed from the built-in models |
| Bypass feed (slots 1/3/4/5/7) | **TPU only**: 95A HF, 90A, 85A, and 75A. Avoid slot 4 for multicolour TPU jobs (risk of the filament slipping off) |
| Mixing | Multicolour TPU, and mixing 1.75 mm with 2.85 mm TPU, are both supported |

Other filament notes [Official]:

- Cold-pull with PLA or PETG (2–3 times, never with CF/GF) before printing TPU in a hotend that has printed other materials. The 2.85 mm hotend has no automatic cold-pull, so use the unclogging pin instead.
- TPU drying: 75 °C for 18 h (AMS 3P dryer or AMS HT) or 70 °C for 8 h in an oven.
- PVA must be thoroughly dry.
- After a high-temperature print, wait for the chamber to cool before printing PLA, to avoid clogs.
- **CMYKW colour mixing**: use the Bambu PLA Palette set (Cyan, Magenta, Yellow, White, Translucent Black) with Studio's colour-mixing database. Colours mix by layering, not by blending in the nozzle. giga.de got about 24 visible colours from 5 filaments [3rd-party].

### 5.4 Limits

- No active chamber heating; ABS, ASA, PA, and PC rely on passive heat (45–50 °C measured).
- 300 °C max nozzle temperature.
- No PPS.
- The only 2.85 mm material is TPU.
- Only 2 slots can dry filament without an external AMS.

---

## 6. Unboxing and first-time setup [Official, P3C AMS Combo Unboxing Guide and First Print Guide]

### 6.1 Before you start

- The P3C arrives as **two boxes** (printer and AMS 3P), which may be delivered separately. Open both together.
  - The AMS 6-pin cable is in the printer's top cardboard.
  - The AMS install screws may be in the P3C toolbox, on top of the AMS box, or in both.
- Get a second person to help with lifting (26.5 kg assembled).
- **No filament is included** with the base Combo [3rd-party].
- Keep all packaging for future transport. Bambu also publishes a packing guide.

### 6.2 Printer

1. Remove the top foam, lift the printer out by the moisture-proof bag, and place it on the floor or a low surface. Remove the side-window film and the top cardboard, which contains the toolbox, screen, power cable, Bambu Bus 6-pin cable, and FEP tubes.
2. **Unlock the toolhead**:
   - Remove the cable-chain foam and cut all zip ties, taking care not to cut belts or cables.
   - Pull the toolhead forward, remove the foam behind it, then push it back.
   - Check that the cable-chain and toolhead stops don't overlap.
   - Remove the air-filter cover tape and the LED tape.
3. **Unlock the heatbed**:
   - Use the H2.0 key to remove the **6 red-marked screws** and the 2 transport fixtures. Put the magnet on the key to catch the screws.
   - **Leave the foam under the bed until after initial calibration.**
   - Check that the magnet hasn't stuck to a rod or lead screw, which would stop the Z motor.
4. **Unlock the SwapTek rack**: remove the 2 screws and the two red fasteners (front and rear parts).
5. **Install the screen**:
   - Tilt the screen shaft up.
   - Plug in the cable with even pressure from both hands. Don't yank it.
   - Slide the shaft right until it clicks.

### 6.3 AMS 3P

1. Unbox the AMS and lay it back. Keep the top-lid tape on for now.
2. Remove the PrintTool packaging, then lower the PrintTools and straighten their tubes.
3. Remove the films and tapes, take off the magnetic side panels, and remove the slot foam. Re-seat the filament support shaft if it came loose.
4. **With the printer powered off**, place the AMS on top. Plug the **Tool Control Board cable** into the printer's port; there are two routing methods. Align the locating pins and fix the AMS with **4 screws** (H1.5 key).
5. **Install the PrintTools**:
   - Tilt each one, align its orange locating frame with the orange dock hook, and let the magnet snap it in.
   - The nozzle must press on the flow-blocker pad.
   - Install all 5 and make sure the tubes aren't tangled.
   - The printer checks the tool positions at power-on and tells you if any tool is in the wrong dock.
6. Put the desiccant beside the lid struts and refit the side panels.
7. Connect the AMS to the printer with the Bambu Bus 6-pin cable (rear ports).

### 6.4 Power-on and first print

1. Check that the voltage label matches your mains, then power on. Follow the on-screen **initial calibration**, which takes about **45 minutes** [3rd-party, CNC Kitchen]:
   - tool and dock positions
   - motor noise cancellation
   - resonance / vibration compensation
   - bed levelling
2. **Remove the foam under the heatbed** after calibration.
3. Connect to Wi-Fi, scan the screen QR code with **Bambu Handy** to bind your account, and **update the firmware to 01.01.00.00 or later**. The update reduces the Z bottoming-out noise and improves manual loading.
4. **Loading filament**:
   - Put the spools in their slots. **Don't push filament into the PrintTools yet.**
   - Go to Filament, tap Refresh to read the RFID tags, then tap AMS Load, Select All, Load.
   - When each prompt appears, push the filament through the upper and lower funnels until it stops.
   - Tip: pre-feed the next spool to just above its PrintTool while the previous one is purging. This saves about a minute.
   - Cut off any bent or worn filament tip first.
   - Allow 10–15 minutes for the first load of 5 spools [3rd-party, CGMagazine].
5. **First print**: on the screen, go to Files, pick the built-in **scraper handle**, confirm the plate and hotend settings, match the filaments, and tap Print. A USB drive is recommended for video and history.
6. When the print is done, let it cool, flex the plate to remove the part, then scrape off the purge lines.

### 6.5 Common setup issues [Official]

| Symptom | What it means / what to do |
|---|---|
| "Unconfirmed load", or "Load Filament" won't start | Filament was pushed into the PrintTool before tapping Load, which triggered the Hall sensor early. Rewind the spool, pull the filament out, then use the on-screen procedure |
| Grinding noise when the bed reaches the bottom | Normal: this is the spring-tensioned Z belt. Update the firmware. Optionally, fit the Z-tensioner slider screw from the toolbox, but you must then check Z belt tension every 2 months |
| Table shakes during printing | Normal: the anti-vibration feet isolate the frame, and quality is unaffected |
| Rack has dropped after power-off | By design it doesn't rise on boot. Raise it from the screen, Handy, or Studio, or print the built-in "SwapTek Rack maintenance block" to prop it up |

---

## 7. Calibration routines [Official]

| Routine | Where | Notes |
|---|---|---|
| Docking Calibration | Settings > Calibration > Docking Calibration | The Hall sensor finds each dock magnet in XYZ, then verifies with pick-and-place tests and a second pass. It flags the result as unreliable if the passes differ. Run it if tool changes misbehave |
| Nozzle Offset Calibration | Calibration > Print Calibration | Uses the toolhead eddy sensor and the offset sensor behind the bed. Run it if you see layer shifts after a tool change. Also runs automatically ("Full-Auto Calibration") before prints |
| Auto Bed Leveling | Calibration > Print Calibration | 6x6 points at room temperature, then 6x6 again at a 55 °C bed, with the nozzle at 140 °C |
| Pre-print local leveling | Print options | **Auto** does a 5-point probe and only re-levels if needed; **On** always re-levels the model area |
| Vibration Compensation | Calibration > Print Calibration | Run after belt tensioning or lubrication |
| Motor Noise Cancelling | Calibration > Print Calibration | Reduces motor noise and improves surface finish |
| First Layer Calibration | Calibration > First Layer Calibration | Adjusts Z in 0.010 mm steps. Only use it if the first layer is consistently too high or too low. Test with a 256 x 256 x 0.2 mm square |
| Manual bed tramming | USB G-code `p3c_manual_bed_end.gcode` plus a 2 mm gauge | Only needed after shipping damage, or if the bed was removed and auto-leveling fails. Runs 3 rounds of 4 corners |
| Maintain Heatbed Temperature | Print Options (on by default) | Waits for the bed to stabilise thermally before leveling. Turn it off for faster starts, at the cost of first-layer reliability |

Not available on the P3C: vision-based motion-accuracy calibration (needs the H3C/X2D toolhead camera) and the Vision Encoder.

---

## 8. Firmware updates [Official]

- Update from the screen (Settings > Firmware; the Update button lights up when a new version is available), from Bambu Handy or Studio, or offline from bambulab.com/en/support/firmware-download/p3c.
- **01.01.00.00 (2026-11-24)** highlights:
  - New features:
    - Support for the optional dryer, and for up to 4 external AMS / AMS 2 Pro / AMS HT units on Tool 1
    - Editable auto-refill groups
    - E1 purifier support
    - On-screen loading guidance and a **MiniWiki** for on-screen troubleshooting
    - Toggles for air-printing detection and thermal preconditioning
    - Cold-foil and deboss support, and DrawTool pen and cap recognition
    - High-flow tungsten-carbide hotend support
  - Improvements:
    - Manual loading
    - A UI redesign
    - Maximum AMS drying time raised to 72 h
    - Cold-pull workflow
    - Runout handling: you can now pick a same-type spool in Handy
    - **Opening the door now pauses the print by default**
  - Fixes include a PrintTool sometimes not being returned to the rack, and USB removal affecting surface quality.
- **Known issue in 01.01.00.00**: if you unloaded a hotend on factory firmware (or cut and pulled filament by hand) and then updated, loading that hotend may show a false "Filament extrusion failed". Tap **Retry** and keep pushing the filament gently by hand; this only happens once per hotend.

---

## 9. Maintenance schedule [Official unless noted]

| Interval / trigger | Task |
|---|---|
| Every print (automatic) | Nozzle coarse wipe on the purge-wiper pad, then a fine wipe on the bed's nozzle-wiping plate |
| Regularly | Clean the camera lens(es). Check the extruder gear for debris and brush it out. Wipe the hotends clean while hot, using a cleaning sponge (residue affects tool pick-up) |
| When the screen prompts | **XYZ axis cleaning and lubrication**. The printer monitors axis health and shows a bar that turns red when cleaning is needed. Oil the X/Y rails and Z rods; grease the Z lead screws. Then run Vibration Compensation |
| Periodically | **Toolhead lubrication** using the "Grease for Toolhead" from the toolbox: the FlexFeed cam, and the ToolLock pin and gear. This requires removing the toolhead's left front cover and turning the motors with the Toolhead Motor Release Socket |
| Periodically | **SwapTek rack bearings**: one drop of oil at each end, then move the rack up and down. Screen: Toolbox > PrintTool & Rack Maintenance |
| When the printer prompts (frequency scan) | **Belt tensioning**. For XY: power off, loosen the screw one turn, move the toolhead in circles 3 times, retighten. Z is auto-tensioned unless you fitted the slider screw, in which case check it every 2 months. Afterwards, run Vibration Compensation |
| **1,440 print hours (about 60 days)** | Replace the chamber air filter (H11 + carbon) and brush the rear adaptive-airflow fan |
| Periodically | Clean the part-cooling fan (5015, held by 4 screws), the hotend fan, and the dryer fan |
| As needed | Replace or dry the AMS desiccant. Replace worn PTFE/FEP tubes, cutting them to the original length: FEP 350 mm, rear tubes 510 mm, tube 1 is 423 + 71 mm |
| As needed | If tubes deform after hot engineering prints, re-straighten them on a 65 °C bed for 30 minutes using the printed jig |
| As needed | Run a **Nozzle Cold Pull** (Toolbox) if the extruder often reports overload, and always before TPU |

Spare parts: P3C and H3C share many parts (toolhead parts except the TH board, PrintTool bases, hotends, the purge wiper, rack docks, and the lift motor). With the P2S and X2D it shares only build plates and anti-vibration feet.

---

## 10. Troubleshooting and known issues

### 10.1 Official troubleshooting pages (P3C wiki)

- Circuit troubleshooting
- Filament jam / loading failure: check the pneumatic connectors. Slots 2 and 6 meet their connectors at an angle, so wiggle the tube while feeding.
- First-layer calibration (shared H3C/P3C page): check that the 4 dock-groove screws are tight, re-run docking calibration and bed leveling, and clean the plate.
- Clogging / extrusion resistance / air printing:
  - HMS_0300_0900_0002_0002 is abnormal extrusion resistance.
  - HMS_0300_0900_0002_0004 adds the possibility of tangled external-spool filament.
- Extruder gear cleaning, hotend unclogging, tool-holder cleaning, PrintTool filament sensor test, CraftTool quality, and filament cutter stopper repair (shared H3C pages).
- **Loose purge wiper**: if the nozzle knocks off the wiping pad, re-seat the pad, adjust the purge wiper to leave a small gap below the hotend sock, and tighten the single screw inside the purge chute.
- Clog during a print: clear it, then tap **Continue**, or use power-loss recovery if you had to power off.
- Wrong filament on auto-refill: after swapping a spool, tap **Re-read**, or enable Auto-Read Unloaded Filament.

### 10.2 Issues reported by reviewers [3rd-party]

- **Manual filament loading is the biggest complaint** (Tom's Hardware, CNC Kitchen, FauxHammer, giga.de, CGMagazine). Swapping all 7 spools takes about 5 minutes, and rear slots and brittle filaments are harder. CNC Kitchen nicknamed it the "Manual Material System".
- **Tight access around the tool rack**: Tom's Hardware says there's very little room and reports sharp plastic edges that cut the reviewer, and recommends picking a tool configuration and leaving it.
- FauxHammer's early unit had:
  - a misaligned build plate (the full-bed first-layer test ran off the edge)
  - rough first layers that needed a flow adjustment
  - a cosmetic scratch
  - missing setup QR videos
- Retractable rack limits the view of the part. Layer inconsistencies on standard profiles; "High Quality" profiles were better. The prime tower fell over on one long print (slice-lab/CNC Kitchen).
- Height: about 93.5 cm assembled, and about 1.2 m with the lid open.
- Bambu Studio 2.9.2 known issue: if you start drying without the dryer's power adapter connected, the dryer may simply not respond (there is no software pre-check).

### 10.3 Unknowns

- Long-term wear of the docks and tools over thousands of swaps.
- Whether more 2.85 mm materials will be released (Bambu: "nothing to announce").
- BirdsEye-enhanced AI monitoring is due in H1 2027.

---

## 11. Pros and cons from reviews

**Pros**

- Fast tool changes (about 6 s) with near-zero purge waste.
- Very large time savings on multicolour prints: CGMagazine saw about 18 h drop to about 4 h against an H2S, and giga.de saw 5h54m against 14h17m on an H2C.
- Excellent multicolour quality; CNC Kitchen says only the H3C matches it.
- Tom's Hardware calls the FlexFeed extruder "maybe the best extruder I've reviewed". It runs almost any spool, and all nozzles are hardened.
- True multi-material: TPU 75A and rigid parts in one print, mixed nozzle sizes, and CraftTools.
- Every tool reaches the whole bed. Hotends are easy to service (3 screws).
- Integrated filter and E1 purifier integration. A familiar Bambu workflow (Studio, Handy, MakerWorld).
- About half the price of the H3C.

**Cons**

- Manual loading and unloading on the AMS 3P.
- No built-in drying; the optional dryer covers only 2 slots.
- No active chamber heating, a 300 °C limit, and no Ethernet.
- Very tall, heavy, and needs a lot of clearance.
- Cramped, sharp-edged access to the tools.
- Ships with 5 tools for 7 docks.
- External AMS units share Tool 1 and purge like a normal AMS.
- No toolhead camera or Vision Encoder.
- Single-colour prints see little speed advantage (CGMagazine).

**Ratings**: FauxHammer 4/5, CGMagazine 8.5/10, and Tom's Hardware positive overall but "not quite" best-of-2026. giga.de is enthusiastic.

---

## 12. What the P3C lacks compared with the H3C [Official FAQ, plus bambuhub and CGMagazine]

| | P3C | H3C |
|---|---|---|
| Price (Combo) | $1,149 (AMS 3P, 5 tools) | $2,499 (AMS 3H, 9 tools) |
| Build volume | 256 x 256 x 260 mm | 330 x 320 x 325 mm |
| Tool docks / included | 7 / 5 (all 1.75 mm) | 9 / 9 (8 x 1.75 mm and 1 x 2.85 mm) |
| Max colours with external AMS | 22 | 24 |
| Nozzle / bed max | 300 °C / 110 °C | 350 °C / 120 °C |
| Chamber | Passive. Right auxiliary fan standard, left optional | Active heating to 65 °C |
| AMS loading | Manual (AMS 3P) | Automatic (AMS 3H) |
| Drying | Optional, 2 slots, 75 °C DC | Built in, 2 slots, 85 °C AC |
| Toolhead camera / motion calibration / Vision Encoder | No | Yes |
| Heatbed RGB status light | No | Yes |
| 2D CraftTool area | 230 x 230 mm | 300 x 300 mm |
| Max speed / accel | 1,400 mm/s / 25,000 mm/s² | Same per bambuhub [3rd-party] |

---

## 13. Software versions

- **Bambu Studio**: P3C support was first added in **2.9.2** (tag v02.09.02.62, 2026-11-24): "Studio now supports the Bambu Lab P3C multi-nozzle 3D printer."
  - Version 2.9.1 (2026-11-03) added the H3C but **not** the P3C.
  - The current version is **2.9.2.65** (2026-12-08), which fixes Linux/Flathub, Windows 11 Smart App Control (unsigned DLL), and Windows 7 issues.
  - P3C-specific changes in 2.9.2: with a 0.2 mm nozzle in single-diameter mode, the first-layer infill line width is 0.6 mm; the flush-volume limit was raised to 2000 mm³; mixed-diameter slicing is available.
  - OrcaSlicer and other slicers can export G-code, but **no P3C profiles were found for them**, and Bambu-specific features (tool pre-heat, mixed-diameter, AI) will be missing [3rd-party, SimplyPrint].
- **Bambu Handy**: **[UNCERTAIN] No release note naming the minimum Handy version for the P3C was found.** Handy is required to bind the printer (by scanning the screen QR code), and it handles monitoring, remote start, runout spool selection, and BirdsEye-less CraftTool alignment photos. Install the latest version from the App Store or Google Play.
- **Bambu Suite** is used for 2D CraftTool jobs, according to the wiki's FAQ.
- **MakerWorld** has P3C/H3C pre-configured models and print profiles.

---

## 14. Bundles and accessories (US launch pricing) [3rd-party: bambuhub, giga.de, MatterHackers, CGMagazine]

| Bundle | Contents | Price |
|---|---|---|
| P3C Combo | Printer, AMS 3P, 5 x 0.4 mm 1.75 mm PrintTools | $1,149 / €1,149 |
| Multi-Colorist Combo | Adds 2 PrintTools (7 docks filled) | $1,299 (with 2 PLA spools: $1,319) |
| Multi-Material Combo | Adds 1 x 1.75 mm and 1 x 2.85 mm PrintTool, plus TPU 75A | $1,319 (early-bird $1,299 until Dec 3) |
| Complete Experience Combo | Adds 1 x 1.75 mm and 1 x 2.85 mm PrintTool, PLA Palette CMYKW, TPU 75A, E1 Purifier, Bambu Station | $1,699 / €1,699 |

Single PrintTools cost about €99.99 each, the dryer module about €159.90, and the Multi-Size Hotends Kit from €149.95 [3rd-party, giga.de and slice-lab]. Other accessories: Bambu Station (P3C-compatible; 422 x 477 x 571 mm, 18.7 kg), Bambu Station L, CraftTool kits, the BirdsEye camera, a left auxiliary fan, and the External AMS Filament Buffer.

---

## 15. Sources

### Official (Bambu Lab)

- https://wiki.bambulab.com/en/p3c (P3C wiki home; downloaded directly)
- https://wiki.bambulab.com/en/p3c/manual/faq
- https://wiki.bambulab.com/en/p3c/manual/unboxing-p3c-ams-combo
- https://wiki.bambulab.com/en/p3c/manual/first-print
- https://wiki.bambulab.com/en/p3c/manual/batch-load-unload-filament-guide
- https://wiki.bambulab.com/en/p3c/manual/acc-in-the-box
- https://wiki.bambulab.com/en/p3c/manual/main-components
- https://wiki.bambulab.com/en/p3c/manual/ams-connection-guide
- https://wiki.bambulab.com/en/p3c/manual/cooling-fan-system
- https://wiki.bambulab.com/en/p3c/manual/screen-operation-guide
- https://wiki.bambulab.com/en/p3c/manual/print-with-external-spool
- https://wiki.bambulab.com/en/p3c/manual/unconfirmed-load-introduction
- https://wiki.bambulab.com/en/p3c/manual/filament-compatibility-guide
- https://wiki.bambulab.com/en/p3c/manual/tpu-printing-guide
- https://wiki.bambulab.com/en/p3c/manual/firmware-release-history
- https://wiki.bambulab.com/en/p3c/troubleshooting/clear-filament-jam
- https://wiki.bambulab.com/en/p3c/troubleshooting/p3c-h3c-nozzle-wiping-issues-loose-purge-wiper
- https://wiki.bambulab.com/en/p3c/maintenance/periodic-maintenance
- https://wiki.bambulab.com/en/p3c/maintenance/ams_3p
- https://wiki.bambulab.com/en/p3c/maintenance/belt_tension
- https://wiki.bambulab.com/en/p3c/maintenance/lubricate-x-y-z-axis
- https://wiki.bambulab.com/en/p3c/maintenance/manual-bed-tramming
- https://wiki.bambulab.com/en/ams3p
- https://wiki.bambulab.com/en/h3c/manual/swaptek-workflow-and-function (shared H3C/P3C page)
- https://wiki.bambulab.com/en/h3c/manual/mixed-nozzle-size-printing (shared H3C/P3C page)
- https://wiki.bambulab.com/en/h3c/manual/extruder-motor-resistance-detection-and-air-printing-detection (shared H3C/P3C page)
- https://wiki.bambulab.com/en/h3c/troubleshooting/first-layer-quality-calibration (shared H3C/P3C page)
- https://wiki.bambulab.com/en/software/bambu-studio/release (Studio release-note index)
- https://forum.bambulab.com/t/bambu-lab-p3c-is-here-tool-changer-now-standard/263276 (official launch post)
- https://technode.global/?p=998723 (Bambu Lab press release, reprinted)
- https://github.com/bambulab/BambuStudio/releases and https://api.github.com/repos/bambulab/BambuStudio/releases/tags/v02.09.02.62 (Studio 2.9.2 and 2.9.2.65 release notes)
- Not retrievable (returned 403/402 to automated fetches; listed for you to open in a browser):
  - https://bambulab.com/en/p3c
  - https://store.bambulab.com/products/p3c (and the us.store version)
  - https://bambulab.com/en-us/support/documentation/1177727024848715776 (the official "Documentation" page linked from the wiki, which should host the Quick Start Guide PDF)
  - https://bambulab.com/en/support/firmware-download/p3c

### Third-party

- https://www.fauxhammer.com/reviews/3d-printers/bambu-lab-p3c-review-brilliant-colour-printing-infuriating-missing-convenience/
- https://www.giga.de/tech/bambu-lab-p3c-im-test-dieser-neue-3d-drucker-veraendert-alles--01M86TE2V9B4VCD8BS91AFVZZW
- https://tomshardware.com/3d-printing/bambu-lab-p3c-review (body not retrievable; verdict, pros, and cons taken from search excerpts)
- https://www.cgmagonline.com/?p=1182984
- https://stack-archive.com/blog/bambu-lab-p3c-review-tool-changer-manual-ams-2026 (summarises Tom's Hardware and CNC Kitchen)
- https://slice-lab.com/en/guide-bambu-p3c (summarises CNC Kitchen measurements)
- https://bambuhub.net/printers/p3c
- https://www.matterhackers.com/store/l/bambu-lab-p3c-combo-3d-printer/sk/MPX0D9YZ
- https://simplyprint.io/compatibility/bambu-lab-p3c.md
- https://technode.com/2026/11/25/bambu-lab-launches-1149-p3c-with-seven-slot-tool-changer/
- https://neowin.net/news/bambu-lab-p3c-3d-printer-promises-near-h3c-features-at-half-price (403; only search-snippet content was used)
- https://all3dp.com/4/bambu-lab-launches-the-p3c-the-bambu-lab-toolchanger-most-of-you-will-actually-buy/ (403; not used beyond its headline)


---

<!-- Part 2: full copy of Documentation/Bambu-Studio-reference.md -->

**Part 2** (also kept separately as `Documentation/Bambu-Studio-reference.md`)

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


---

<!-- Part 3: full copy of Documentation/Printer-control-reference.md -->

**Part 3** (also kept separately as `Documentation/Printer-control-reference.md`)

# Bambu Lab P3C: Programmatic Control Reference (LAN, from a Mac)

Researched 2026-12-16. Bambu's own wiki (wiki.bambulab.com) refused automated fetches (HTTP 402) during this research, so the Bambu-specific claims below come from community projects and third-party guides. They are cited, and the points that are not yet confirmed for the P3C are marked **UNVERIFIED**. Check them on the printer's screen before relying on them.

---

## 1. Quick summary

| Item | Value for the P3C |
|---|---|
| Printer | Bambu Lab P3C. Launched 2026-11-24. Tool changer ("Swaptek") with 7 PrintTool slots (5 x 0.4 mm tools included). Wi-Fi only, built-in camera. Nozzle max 300 C, bed max 110 C, 256 x 256 x 260 mm. No active chamber heater (it only reports chamber temperature). |
| Launch firmware | 01.01.00.00 (2026-11-24). It launched after the 2025 Authorization Control change, so it ships with it. |
| Control protocol | MQTT over TLS, `PRINTER_IP:8883`, user `bblp`, password = LAN access code |
| Topics | subscribe `device/{SERIAL}/report`, publish `device/{SERIAL}/request` |
| File transfer | Implicit FTPS, `ftps://PRINTER_IP:990`, user `bblp`, password = access code |
| Camera | RTSPS, `rtsps://bblp:{ACCESS_CODE}@PRINTER_IP:322/streaming/live/1`. Needs the "LAN Only Liveview" setting turned on. |
| Required for third-party **control** | LAN Only mode **and** Developer Mode. Without them, third-party tools can read status only. |
| Best Python options | `paho-mqtt` directly (most transparent, matches OpenBambuAPI), or `bambulabs_api` (convenient, but has caveats below) |
| Home Assistant | `ha-bambulab` v3.0.0+ supports the P3C and AMS 3P (v3.0.1 released 2026-12-16) |

---

## 2. Authorization Control, Bambu Connect, LAN Only and Developer Mode

### What changed in 2025
- In January 2025 Bambu announced "Authorization Control" firmware: first X1 01.08.05.00 (2025-03-12), then P1 01.08.02.00 and A1 01.05.00.00. With it, commands that start prints, move axes, change temperatures or bind the printer must come from Bambu-authorized software (Bambu Studio, Bambu Handy, Bambu Connect), **even in LAN mode**.
- **Bambu Connect** is Bambu's official go-between for third-party slicers. Orca and others hand the sliced file to Bambu Connect, which sends it to the printer. It is not a scripting API.
- **Developer Mode** was Bambu's answer to the backlash. It is an option *inside LAN Only mode*. With it on, the printer opens the MQTT channel, the live stream and FTP and **accepts commands without checking where they came from**. The cost: no Bambu Cloud, no Bambu Handy remote access, and no Bambu support for third-party setups.

### What works today (Dec 2026)
Based on the SimplyPrint help article (updated 2026-05-25), the ha-bambulab README and The Cold Pull's guide:

| Printer mode | Third-party read (status, temps, progress) | Third-party control (start/pause/stop, G-code, temps) |
|---|---|---|
| Cloud mode (default) | Yes (LAN MQTT reads still work) | **No.** Only the chamber light, per ha-bambulab. |
| LAN Only, Developer Mode off | Yes | **No.** Bambu Studio and Bambu Connect still work. |
| LAN Only + **Developer Mode** | Yes | **Yes**, the full MQTT/FTPS/camera surface below |

Other effects of LAN Only + Developer Mode:
- Bambu Studio still works over the LAN. It finds the printer in the Device tab (lock icon), or you can use "Bind with Access Code" with the IP.
- Firmware updates through Handy stop working. Update from the SD card or USB, or switch back to cloud mode for a while. Firmware downgrades have been possible.
- microSD printing and status reporting are unaffected by authorization.

### Does the P3C have Developer Mode?
- **Likely yes, but Bambu's own documentation could not be checked.** Printago's P3C page ("Verified by Printago on this exact model") says to "enable LAN Mode and Developer Mode in the printer's network settings, then note the Access Code". ha-bambulab ships P3C support with code comments based on observed P3C devices. The Cold Pull says it "couldn't confirm" Developer Mode for the P3C from Bambu's pages. SimplyPrint marks its own P3C connection as "not confirmed on the P3C yet".
- Precedent: the H2D has had Developer Mode since its first firmware (01.01.00.00), and every model since 2025 has shipped with it. **Check on the printer:** Settings > WLAN/Network > LAN Only mode on > the Developer Mode toggle should appear on the same page. If it is missing, third-party control will be read-only.

### What the user must set up on the printer
1. Connect the printer to the **same Wi-Fi/LAN as the Mac** (not a guest network, which usually blocks device-to-device traffic). Give it a DHCP reservation so the IP doesn't change.
2. Settings > WLAN (network page): turn on **LAN Only mode**. Note the **8-character Access Code** and the **IP address** shown on that page.
3. On the same page: turn on **Developer Mode** and accept the warning. Power-cycle after enabling it the first time (SimplyPrint's advice).
4. For the camera: turn on **"LAN Only Liveview"** (Settings > General; the label varies by firmware).
5. Note the **serial number** (Settings > Device/About on the screen, or the sticker on the printer). It is the MQTT topic ID and the TLS certificate CN.

Keep the access code secret. Anyone on your LAN with it has full control of a 300 C heater and moving machinery.

---

## 3. LAN MQTT interface

Source: OpenBambuAPI `mqtt.md`, `tls.md`, `examples/mqtt.py` (repo last updated 2026-08-07).

### Connection
- Broker: `mqtts://PRINTER_IP:8883` (TLS required)
- Username: `bblp`
- Password: LAN access code
- Subscribe: `device/{SERIAL}/report` (wildcard `#` allowed)
- Publish: `device/{SERIAL}/request`
- **TLS verification (do it properly):** the printer's certificate is issued by the Bambu Lab CA (`examples/ca_cert.pem` in OpenBambuAPI) with `CN=<serial number>`. Trust that CA and send the **serial as the SNI/server name**, not the IP. OpenBambuAPI's example subclasses `paho.mqtt.client.Client` to do this. Many libraries, including `bambulabs_api`, instead use `CERT_NONE` and `tls_insecure_set(True)`. That works, but it skips verification.

### Message shape
```json
{ "<type>": { "sequence_id": "0", "command": "<command>", ... } }
```
Replies arrive on `report` with the same `sequence_id` and `command`, plus `result` ("success", case-insensitive) and sometimes `reason`. **Always include `sequence_id`, and `param` where documented.** bambulabs_api issue #183 (P2S, Developer Mode) found that `pause`/`resume`/`stop` without `sequence_id` and `param` are **silently ignored**. With them, the printer answers `"result": "SUCCESS"` at once.

### Commands (exact JSON from OpenBambuAPI unless noted)

**Full status (pushall)**. P-series printers send only changed fields, so ask for everything once after connecting. OpenBambuAPI cautions against calling this often on weak hardware. Don't poll it in a loop: listen to the pushed deltas instead.
```json
{"pushing": {"sequence_id": "0", "command": "pushall", "version": 1, "push_target": 1}}
```
Useful fields in `report.print`: `gcode_state` (IDLE, PREPARE, RUNNING, PAUSE, FINISH, FAILED), `mc_percent`, `mc_remaining_time` (minutes), `layer_num`/`total_layer_num`, `nozzle_temper`/`nozzle_target_temper`, `bed_temper`/`bed_target_temper`, `chamber_temper`, `print_error`, `hms` (health/error list), `ams`, `lights_report`, `ipcam`.
P3C notes from ha-bambulab: the "nozzle temperature" may briefly describe a *docked* PrintTool after a tool change (issue #2490). Tool-rack data appears in the extruder/hotend-rack blocks. The AMS 3P shows up as AMS unit id 33-ish with model "Unknown" in older parsers.

**Start a print from a .3mf already on the printer (print.project_file)**
```json
{"print": {
  "sequence_id": "0", "command": "project_file",
  "param": "Metadata/plate_1.gcode",
  "project_id": "0", "profile_id": "0", "task_id": "0", "subtask_id": "0",
  "subtask_name": "",
  "file": "",
  "url": "ftp:///myfile.3mf",
  "md5": "",
  "timelapse": true, "bed_type": "auto",
  "bed_levelling": true, "flow_cali": true, "vibration_cali": true, "layer_inspect": true,
  "ams_mapping": "", "use_ams": false
}}
```
- `param` = the plate's G-code inside the 3mf. The .3mf must be **sliced** (exported from Bambu Studio as "Export plate sliced file" or sent to the printer), so `Metadata/plate_N.gcode` exists inside it.
- `url`: older printers (X1/P1/A1) use `file:///sdcard/<path>`. **Every other model, including the P3C, uses `ftp:///<path>`**, per ha-bambulab's `build_print_project_file_command`. Subfolders work: `ftp:///cache/foo.3mf`.
- ha-bambulab also sends `bed_leveling` (spelled this way), `auto_bed_leveling` (0/1) and `extrude_cali_flag` (0/1), "the way Bambu Studio does". Newer printers decide from these integers and calibrate anyway when they're missing.
- `ams_mapping`: an array that maps each filament index in the file to an AMS slot (`-1` = unused). OpenBambuAPI's 5-element rule is written for the 4-slot AMS. **For the P3C's PrintTools/AMS 3P, the mapping isn't documented (UNVERIFIED)**: ha-bambulab notes that Bambu Studio maps the P3C's virtual slots onto its PrintTools. The safest approach is to start multi-material jobs from Bambu Studio. For scripted jobs, copy the `ams_mapping` that Bambu Studio sends for the same file (ha-bambulab logs the mapping seen when a print starts). A wrong mapping makes the printer pause and not start.

**Pause / resume / stop** (send with QoS 1)
```json
{"print": {"sequence_id": "0", "command": "pause",  "param": ""}}
{"print": {"sequence_id": "0", "command": "resume", "param": ""}}
{"print": {"sequence_id": "0", "command": "stop",   "param": ""}}
```

**Raw G-code** (`\n` separates lines)
```json
{"print": {"sequence_id": "0", "command": "gcode_line", "param": "M140 S60\n", "user_id": "1234"}}
```

**Set temperatures**: there is no dedicated command. Use `gcode_line` with `M104 S<t>` (nozzle) and `M140 S<t>` (bed). Caveat from bambulabs_api: newer P1/X1/A1 firmware ignores `M140` and needs `M190` (set and **wait**), which blocks the G-code queue. Behavior on the P3C is **UNVERIFIED**, so test while you're watching the printer.

**Print speed** (1 = silent, 2 = standard, 3 = sport, 4 = ludicrous)
```json
{"print": {"sequence_id": "0", "command": "print_speed", "param": "2"}}
```

**Lights**. All timing fields must be present, even for on/off.
```json
{"system": {"sequence_id": "0", "command": "ledctrl", "led_node": "chamber_light", "led_mode": "on",
            "led_on_time": 500, "led_off_time": 500, "loop_times": 1, "interval_time": 1000}}
```
`led_node`: `chamber_light`, `work_light`. ha-bambulab also uses `chamber_light2` and `heatbed_light` on newer models.

**AMS**
```json
{"print": {"sequence_id": "0", "command": "ams_control", "param": "resume"}}
{"print": {"sequence_id": "0", "command": "ams_change_filament", "target": 0, "curr_temp": 0, "tar_temp": 0}}
{"print": {"sequence_id": "0", "command": "ams_filament_setting", "ams_id": 0, "tray_id": 0,
           "tray_info_idx": "GFL99", "tray_color": "FF0000FF", "nozzle_temp_min": 190,
           "nozzle_temp_max": 230, "tray_type": "PLA"}}
```
`ams_control` params: `resume`, `reset`, `pause` (ha-bambulab also uses `done`). ha-bambulab uses a newer `ams_change_filament` form with `ams_id`/`slot_id`. On the P3C/H3C, ha-bambulab **disables the AMS switch and RFID-read commands**, because tool changes are handled by the PrintTool system. Don't send `ams_change_filament` to a P3C.

**Other**: `print.skip_objects` (`obj_list` of object IDs from `slice_info.config`), `print.print_option` (auto_recovery, etc.), `system.get_access_code`, `info.get_version`.

---

## 4. File upload (FTPS) and camera

### FTPS
- `ftps://PRINTER_IP:990`, **implicit TLS**, user `bblp`, password = access code (OpenBambuAPI `ftp.md`).
- Python's `ftplib.FTP_TLS` only does explicit TLS. Use a subclass that wraps the socket on connect, as bambulabs_api's `ftp_client.py` and ha-bambulab do, then call `prot_p()`.
- Upload to the root (`STOR myfile.3mf`), then print it with `url: "ftp:///myfile.3mf"`. bambulabs_api treats an FTP reply containing `226` as success.
- If port 990 answers in cleartext (an SSL `WRONG_VERSION_NUMBER` error), the printer is refusing FTPS. Usually that means Developer Mode or LAN mode is off (ha-bambulab logs this case).
- Some newer printers also have a separate file protocol on TCP 6000 (OpenBambuAPI `lan-file-tunnel.md`). FTPS is the documented route.

### Camera
- Per ha-bambulab's feature table, the P3C (like the H2/H3/P2/X1 families) uses **RTSPS on port 322**: `rtsps://bblp:<ACCESS_CODE>@PRINTER_IP:322/streaming/live/1`.
- It's off by default on newer models. Turn on **"LAN Only Liveview"** on the printer. The `ipcam.rtsp_url` field in the report shows `"disable"` until you do.
- Test from the Mac with `ffplay`/VLC. The certificate is self-signed by the Bambu CA, so you may need to allow it.
- (The A1/P1 use a different JPEG stream on TCP 6000. Not applicable to the P3C.)

---

## 5. Libraries and tools (status Dec 2026)

| Project | Status | Newer-printer support |
|---|---|---|
| **OpenBambuAPI** (github.com/Doridian/OpenBambuAPI) | Docs repo. Last commit 2026-08-07. | Protocol reference, with some H2D/H2S/P2S notes (video). Nothing P3C-specific. |
| **bambulabs_api** (PyPI `bambulabs-api`, github.com/BambuTools/bambulabs_api) | 2.6.6 on PyPI (2026-01-31). Last repo commit 2026-08-13. Python 3.10+. | README: X1 "not fully supported", H2D "not tested". Open issues on P2S (#183 ignored pause/resume/stop, #184 AMS parsing) and H2D AMS mapping (#153). No P3C mention. Uses unverified TLS, hardcodes `bed_type: textured_plate`, `vibration_cali: True`, and `url: ftp:///` in `start_print`. |
| **ha-bambulab** (github.com/greghesp/ha-bambulab) | Very active: v3.0.0 (2026-12-12), v3.0.1 (2026-12-16). Needs HA 2026.6+. | Lists A1, A1 Mini, A2L, P1P, P1S, P2S, P3C, X1/X1C/X1E, X2D, H2C, H2D, H2D Pro, H2S, H3C. P3C and AMS 3P support added in PR #2365. Includes `pybambu`, the best-maintained Python model of new-printer quirks. |
| **paho-mqtt** | Standard MQTT client | Works with anything. Pair it with OpenBambuAPI's TLS/SNI example. |

**Recommendation:** use **paho-mqtt + OpenBambuAPI JSON** for scripts (example below), so you control every field and can verify TLS. Use `ha-bambulab`'s `pybambu` source as the reference for P3C-specific behavior. Use bambulabs_api only for quick experiments, and don't trust its pause/stop on newer firmware until #183 is fixed. For home automation and dashboards, use Home Assistant + ha-bambulab (install from Marketplace on HA 2026.11+, or HACS on older versions).

### Mac setup note
Python 3 is installed on this Mac through Homebrew. Set up a virtual environment:
```bash
python3 -m venv ~/bambu-venv && source ~/bambu-venv/bin/activate
pip install paho-mqtt            # for the script below
curl -o ca_cert.pem https://raw.githubusercontent.com/Doridian/OpenBambuAPI/main/examples/ca_cert.pem
```

---

## 6. Minimal, safe example (status + start an already-uploaded .3mf)

Written from OpenBambuAPI `mqtt.md`, `tls.md` and `examples/mqtt.py`, plus ha-bambulab's `build_print_project_file_command` for the P3C URL format. **It hasn't been tested on a P3C.** Run it the first time while standing at the printer.

Safety features: it verifies TLS against the Bambu CA, starts only if the printer reports `IDLE`/`FINISH`/`FAILED` with no `print_error`, prints the full command and asks for a typed confirmation, and never sends G-code, heater or motion commands.

```python
#!/usr/bin/env python3
"""p3c_status_and_print.py - read P3C status; optionally start a sliced .3mf already on the printer.

Usage:
  export BAMBU_IP=192.168.1.50 BAMBU_SERIAL=XXXXXXXXXXXXXXX BAMBU_CODE=12345678
  python p3c_status_and_print.py                 # status only
  python p3c_status_and_print.py myfile.3mf 1    # start plate 1 of ftp:///myfile.3mf (asks to confirm)
"""
import json, os, ssl, sys, threading, time
import paho.mqtt.client as mqtt

IP, SERIAL, CODE = os.environ["BAMBU_IP"], os.environ["BAMBU_SERIAL"], os.environ["BAMBU_CODE"]
CA_FILE = os.environ.get("BAMBU_CA", "ca_cert.pem")   # OpenBambuAPI examples/ca_cert.pem
REPORT, REQUEST = f"device/{SERIAL}/report", f"device/{SERIAL}/request"
SAFE_TO_START = {"IDLE", "FINISH", "FAILED"}

state: dict = {}
got_status = threading.Event()
seq = 0


def next_seq() -> str:
    global seq
    seq += 1
    return str(seq)


class MQTTSClient(mqtt.Client):
    """paho client that sends the printer serial as TLS SNI (cert CN = serial), per OpenBambuAPI."""
    def __init__(self, *a, server_name=None, **kw):
        super().__init__(*a, **kw)
        self._server_name = server_name

    def _ssl_wrap_socket(self, tcp_sock):
        orig = self._host
        if self._server_name:
            self._host = self._server_name
        try:
            return super()._ssl_wrap_socket(tcp_sock)
        finally:
            self._host = orig


def on_connect(client, userdata, flags, reason_code, properties):
    print("Connected:", reason_code)
    client.subscribe(REPORT)
    client.publish(REQUEST, json.dumps(
        {"pushing": {"sequence_id": next_seq(), "command": "pushall", "version": 1, "push_target": 1}}))


def on_message(client, userdata, msg):
    data = json.loads(msg.payload)
    p = data.get("print")
    if p:
        state.update(p)                    # newer printers send deltas; merge them
        if "gcode_state" in state:
            got_status.set()
        if p.get("command") == "project_file":
            print("project_file reply:", p.get("result"), p.get("reason", ""))


def show_status():
    keys = ["gcode_state", "mc_percent", "mc_remaining_time", "layer_num", "total_layer_num",
            "nozzle_temper", "nozzle_target_temper", "bed_temper", "bed_target_temper",
            "chamber_temper", "print_error", "subtask_name"]
    for k in keys:
        print(f"  {k:22} {state.get(k)}")
    if state.get("hms"):
        print("  hms (health messages):", state["hms"])


def build_project_file(filename: str, plate: int) -> dict:
    # Fields per OpenBambuAPI print.project_file; url form for non-legacy printers per ha-bambulab.
    return {"print": {
        "sequence_id": next_seq(), "command": "project_file",
        "param": f"Metadata/plate_{plate}.gcode",
        "project_id": "0", "profile_id": "0", "task_id": "0", "subtask_id": "0",
        "subtask_name": os.path.basename(filename),
        "url": f"ftp:///{filename}", "md5": "",
        "timelapse": False, "bed_type": "auto",
        "bed_levelling": True, "bed_leveling": True, "auto_bed_leveling": 1,
        "flow_cali": True, "extrude_cali_flag": 1,
        "vibration_cali": True, "layer_inspect": True,
        # Multi-tool mapping for the P3C is undocumented: use_ams False here.
        # For multi-material jobs, start from Bambu Studio or copy the ams_mapping Studio uses.
        "use_ams": False, "ams_mapping": [],
    }}


def main():
    ctx = ssl.create_default_context(cafile=CA_FILE)
    ctx.verify_flags &= ~ssl.VERIFY_X509_STRICT
    client = MQTTSClient(mqtt.CallbackAPIVersion.VERSION2, server_name=SERIAL)
    client.tls_set_context(ctx)
    client.username_pw_set("bblp", CODE)
    client.on_connect, client.on_message = on_connect, on_message
    client.connect(IP, port=8883, keepalive=60)
    client.loop_start()
    try:
        if not got_status.wait(15):
            sys.exit("No status received. Check IP/serial/access code, LAN Only + Developer Mode.")
        time.sleep(2)                      # let remaining deltas arrive
        show_status()

        if len(sys.argv) < 3:
            return
        filename, plate = sys.argv[1], int(sys.argv[2])
        gs, err = state.get("gcode_state"), state.get("print_error", 0)
        if gs not in SAFE_TO_START or err:
            sys.exit(f"Refusing to start: gcode_state={gs}, print_error={err}")
        cmd = build_project_file(filename, plate)
        print(json.dumps(cmd, indent=2))
        print("Check: plate is clear and the correct build plate is fitted, the tools/filament match the file, someone is nearby.")
        if input("Type START to send: ").strip() != "START":
            return
        client.publish(REQUEST, json.dumps(cmd), qos=1)
        time.sleep(10)
        show_status()
    finally:
        client.loop_stop()
        client.disconnect()


if __name__ == "__main__":
    main()
```

If TLS fails with `CERTIFICATE_VERIFY_FAILED`, check that `ca_cert.pem` is the OpenBambuAPI one and that `BAMBU_SERIAL` is exact. Newer models may use a different CA. OpenBambuAPI advises against simply turning verification off. Fall back to `ctx.check_hostname=False; ctx.verify_mode=ssl.CERT_NONE` only on a trusted home LAN, and knowingly.

To stop a print you're watching: `{"print": {"sequence_id": "<n>", "command": "stop", "param": ""}}` with QoS 1. Use pause/resume the same way.

---

## 7. Safety: what never to do remotely

- **Never start a print you can't see.** Confirm in person, or on the camera, that the bed is clear, the right plate is fitted and the right PrintTools/filaments are loaded. A leftover part plus a 1400 mm/s tool changer can crash the toolhead or the tool rack.
- **Never leave heaters on with nobody around**, and don't script "preheat when I'm away" automations. Don't set the nozzle above 300 C or the bed above 110 C (the P3C's limits) or above the filament's rating.
- **Don't send motion G-code (G0/G1/G28, tool-change, extrude) remotely** while the printer is printing, or when you can't see the door, lid and rack. Opening the door pauses prints by default on P3C firmware 01.01.00.00. Don't disable that.
- **Don't send `M190`/`M109` (wait-for-temperature) over `gcode_line`** casually. It blocks the queue.
- **Don't disable safety detections** (`print_option`: air-print, tangle and nozzle-blob detection, `xcam` first-layer/spaghetti) or `hms` alerts from scripts.
- **Don't poll `pushall` in tight loops**, and don't flood MQTT. Subscribe and react to deltas.
- **Don't push firmware updates or `upgrade.*` commands from scripts**, and don't downgrade remotely. Do that at the printer.
- **Don't expose ports 8883/990/322 to the internet** or forward them on your router. Don't share the access code. Developer Mode accepts *any* command from *anyone* on the LAN. Use VPN/Tailscale for remote viewing, and keep a guest/IoT network policy in mind. Regenerate the access code if it leaks.
- **Don't run unattended overnight prints you started remotely** without smoke detection and someone able to cut power.
- **Always have a stop path:** know the on-screen stop and the power switch, and test that your script's `stop` works before relying on it (see bambulabs_api #183).

---

## Sources

- OpenBambuAPI, MQTT: https://github.com/Doridian/OpenBambuAPI/blob/main/mqtt.md
- OpenBambuAPI, FTP: https://github.com/Doridian/OpenBambuAPI/blob/main/ftp.md
- OpenBambuAPI, Video: https://github.com/Doridian/OpenBambuAPI/blob/main/video.md
- OpenBambuAPI, TLS: https://github.com/Doridian/OpenBambuAPI/blob/main/tls.md
- OpenBambuAPI, LAN file tunnel: https://github.com/Doridian/OpenBambuAPI/blob/main/lan-file-tunnel.md
- OpenBambuAPI, Python MQTT example and CA cert: https://github.com/Doridian/OpenBambuAPI/tree/main/examples
- bambulabs_api (PyPI): https://pypi.org/project/bambulabs-api/
- bambulabs_api (GitHub): https://github.com/BambuTools/bambulabs_api
- bambulabs_api docs (Printer API, examples): https://bambutools.github.io/bambulabs_api/api/printer.html and https://bambutools.github.io/bambulabs_api/examples.html
- bambulabs_api issue #183 (pause/resume/stop ignored without sequence_id/param): https://github.com/BambuTools/bambulabs_api/issues/183
- bambulabs_api issues #184 (P2S), #153 (H2D AMS mapping): https://github.com/BambuTools/bambulabs_api/issues/184, https://github.com/BambuTools/bambulabs_api/issues/153
- ha-bambulab README and source (pybambu const.py, utils.py, models.py): https://github.com/greghesp/ha-bambulab
- ha-bambulab releases (v3.0.0 / v3.0.1, P3C support): https://github.com/greghesp/ha-bambulab/releases
- ha-bambulab PR #2365 "add P3C and AMS 3P support": https://github.com/greghesp/ha-bambulab/pull/2365
- ha-bambulab issue #2490 (P3C nozzle temp after tool change): https://github.com/greghesp/ha-bambulab/issues/2490
- SimplyPrint, P3C compatibility page: https://simplyprint.io/compatibility/bambu-lab-p3c
- SimplyPrint, LAN Only and Developer Mode how-to: https://help.simplyprint.io/en/article/bambu-lab-lan-only-mode-and-developer-mode-how-to-enable-xa0hch/
- SimplyPrint, Authorization Control FAQ: https://help.simplyprint.io/en/article/bambu-lab-security-firmware-authorization-control-system-update-will-i-still-be-able-to-use-simplyprint-y2uoor/
- Printago, P3C page: https://printago.io/printers/bambu-lab-p3c
- The Cold Pull, Bambu Studio sending prints / LAN mode / Developer Mode: https://thecoldpull.com/guides/bambu-studio-send-prints/
- BambuHub firmware tracker (P3C 01.01.00.00): https://bambuhub.net/bambu-firmware-tracker
- Bambu Lab wiki, Enable Developer Mode (could not be fetched; cited by the sources above): https://wiki.bambulab.com/en/knowledge-sharing/enable-developer-mode
- Bambu Lab wiki, Third-party integration: https://wiki.bambulab.com/en/software/third-party-integration
- Bambu Lab wiki, P3C firmware release history: https://wiki.bambulab.com/en/p3c/manual/firmware-release-history
- Bambu Lab blog, Updates and Third-Party Integration with Bambu Connect: https://blog.bambulab.com/updates-and-third-party-integration-with-bambu-connect
- All3DP, Bambu Lab promises Developer Mode: https://all3dp.com/4/bambu-lab-responds-to-security-update-controversy-promises-developer-mode/
- All3DP, Authorization Control hits budget printers: https://all3dp.com/4/bambu-labs-controversial-authorization-control-hits-budget-3d-printers/
- Tom's Hardware, Bambu Lab removes third-party app support for P and A series: https://www.tomshardware.com/3d-printing/bambu-lab-removes-third-party-app-support-for-p-and-a-series-3d-printers
