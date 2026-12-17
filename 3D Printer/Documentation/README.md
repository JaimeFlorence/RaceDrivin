# Documentation index

Gathered 2026-12-16. The combined summary is in [`../Bambu-P3C-Knowledge-Base.md`](../Bambu-P3C-Knowledge-Base.md).

## Reference guides (written by Claude from the sources below, with citations)
| File | Covers |
|---|---|
| `P3C-printer-reference.md` | Specs, SwapTek, AMS 3P, filaments, setup, calibration, firmware, maintenance, troubleshooting, reviews |
| `Bambu-Studio-reference.md` | Versions, UI, process settings, multi-colour, calibration, 3MF format, CLI slicing, sending prints |
| `Printer-control-reference.md` | LAN MQTT, FTPS, camera, Developer Mode, libraries, a safe Python example, safety rules |

The three folders below hold downloaded copies of other people's documents. They are kept on this Mac only and are not in git.

## `Bambu-Wiki-P3C/`: official Bambu Lab wiki pages (text extracts)
Downloaded from https://wiki.bambulab.com/en/p3c. The HTML was converted to plain text, and image links appear as `[img:...]`.
- `p3c_index.txt`: the P3C wiki landing page
- `p3c_manual_*`: FAQ, main components, unboxing (AMS combo), first print, screen operation, filament compatibility, batch load/unload, external spool, TPU guide, AMS connection, cooling fans, accessories in the box, unconfirmed-load intro, firmware release history
- `p3c_maintenance_*`: periodic maintenance, belt tension, X/Y/Z lubrication, manual bed tramming, AMS 3P
- `p3c_troubleshooting_*`: filament jam, nozzle wiping / loose purge wiper
- `h3c_*`: H3C pages that the P3C wiki links to (SwapTek workflow, mixed nozzle sizes, extruder detection, first-layer calibration)
- `ams3p.txt`: AMS 3P overview

**Not obtained:** the P3C Quick Start Guide PDF and the bambulab.com product and spec pages, because both sites block automated downloads. Get them at https://wiki.bambulab.com/en/p3c or bambulab.com.

## `Bambu-Studio/`
- `Command-Line-Usage_github-wiki.md`: the official CLI manual (github.com/bambulab/BambuStudio wiki)
- `CLI-options_from-source_PrintConfig.cpp.txt`: CLI option definitions taken from the source code, including flags missing from the wiki
- `Bambu-Lab-P3C-0.4-nozzle_machine-profile.json`: the official P3C 0.4 machine preset (it inherits `fdm_bbl_3dp_001_common`)

## `Printer-Control/`
- `OpenBambuAPI_mqtt.md`: community documentation of the MQTT protocol (github.com/Doridian/OpenBambuAPI)
- `bambulabs_api_issue-183_pause-resume-ignored.json`: GitHub issue showing that commands without `sequence_id`/`param` are ignored
- `ha-bambulab_releases.json`: Home Assistant integration release notes (v3.0.0 added the P3C)
- `ha-bambulab_P3C-issues-search.json`: P3C-related issues in ha-bambulab
