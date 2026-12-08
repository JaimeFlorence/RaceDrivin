#!/bin/zsh
# Sonoma Raceway on the Compact (racedrivc) in a MAME window, with sound.
# Build first (from Thunderhill/): TRACK=sonoma ../.venv/bin/python make_thunderhill.py compact_roms/racedrivc -o ../Sonoma/sc_build
# Hands off for ~15 s while it picks the track and the automatic car. Then:
#   K = turn key, A = gas, S = brake, arrows = steer, N = neutral/drive, 5 = coin, Esc = quit.
# Each drive is saved in Sonoma/drives/<date-time>/ (screenshot a second, drive_log.csv, stop.txt).
HERE=${0:A:h}
ROOT=$HERE/..
RD=$ROOT/djb-rh/rdp-fullscreen/rd.lua
NV=$HERE/sc_build/mame_state
OUT=$HERE/drives/$(date +%Y%m%d-%H%M%S)
mkdir -p $NV/{nvram,cfg} $OUT
cd ${MAME_DIR:-~/MyCode/src/mame}
RD_LUA="$RD" OUT=$OUT AUTOSEL=1 AUTOSEL_DELTA=1200 DRIVE=1 \
exec ./hd racedrivc -rompath "$HERE/sc_build" -window -nomaximize -resolution 1024x576 \
  -nvram_directory $NV/nvram -cfg_directory $NV/cfg -snapshot_directory $OUT \
  -autoboot_script "$ROOT/Thunderhill/where.lua" -skip_gameinfo ${=EXTRA}
