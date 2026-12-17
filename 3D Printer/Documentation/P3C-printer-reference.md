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
