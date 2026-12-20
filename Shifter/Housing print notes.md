# Printed shifter housing (000609-02): print notes

Model: theshanman's Thingiverse model 6432474, **octagon** version. Print files go in `~/Desktop/shifter-housing`.

## How we print it

- Print it the original way: rounded side down on the designer's built-in pad, flat joining face up. This keeps the alignment nub. No loose pins.
- After printing, clean the support out of the two bottom corners of the window between the bezel groove and the mounting plate. The bezel's posts drop in there, and leftover support stops the bezel seating.
- Turn supports on (normal(auto)). Bambu Studio drops command-line support settings unless they are listed in `different_settings_to_system`.

## Bezel groove: one design per bezel

The shift bezel is the black H-pattern disc. It sits in the groove at the **mounting-plate end**, the end with the four-hole plate. The groove at the other end is a different feature. Don't change it. On 2026-12-18 I changed it by mistake; those files are in `DO-NOT-PRINT-wrong-groove`.

| Bezel | Disc thickness | Groove in the model | Status |
|---|---|---|---|
| Original (old style, worn, from our machines) | 13.2 mm | **13.6 mm**, 0.05 mm off each wall | **Fits perfectly** (two-half test piece, dome-down, 2026-12-19) |
| New reinforced (-E, on order from Flippers.com) | not measured yet | 13.7 mm, the designer's original | Keep until the new bezels arrive and are measured |

Original Atari case groove: about 13.8 mm (caliper).

Blue PLA test, groove 13.7 mm, printed flat side down: the original bezel fits close, but a little looser than in the original case. The first 14.9–15.0 mm reading came from fitting the bezel upside down.

## Files

- `octagon-half-nub-bezel13.6.stl`: full half with the 13.6 mm bezel groove, nub and designer's pad. For the original bezel.
- `shifter-housing-octagon-DOMEDOWN-bezel13.6-PLA.3mf`: two full halves for the original bezel, about 5.1 hours and 189 g.
- `bezel-groove-test-13.6.stl` / `bezel-groove-test-13.6-DOMEDOWN-PLA-x2.3mf`: just the bezel end, two copies to join around the bezel, about 2.1 hours and 77 g.
- For the -E bezel, start from the unmodified `Atari_000609-02_Octagon_with_support.stl`.

## PETG (Bambu PETG Matte; white, grey, black, plus one translucent)

- Dry first: 65 °C for about 8 hours in the Creality SpacePi X4.
- Slicer preset: Bambu PETG Matte @BBL P3C, saved in `3D Printer/presets/`. Nozzle 245 °C, plate 70 °C, textured PEI, no glue.
- PETG may shrink differently from PLA, so the 13.6 mm groove is being checked again with the two-half test: `bezel-groove-test-13.6-DOMEDOWN-PETG-Matte-x2.3mf` (about 2.2 h, 74 g). Result: not printed yet.
- Second version to compare: `bezel-groove-test-13.6-DOMEDOWN-PETG-Matte-PLA-interface-x2.3mf`. Same test, but the top layer of the support is PLA (tool 2) with no gap, so it should pop off the PETG cleanly. The command-line slicer crashes on two-filament P3C jobs, so this one is sliced in Bambu Studio only. Result: not printed yet.
