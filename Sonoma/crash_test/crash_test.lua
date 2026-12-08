-- Crash test: Donnie's rd.lua picks the track and the automatic car; then turn the key, hold full gas,
-- wheel straight, and record. OUT = folder for log.csv; snapshots go to MAME's snapshot folder.
dofile(os.getenv("RD_LUA"))
local m = manager.machine
local sp = m.devices[":mainpcb:maincpu"].spaces["program"]
local OUT = os.getenv("OUT") or "."
local STOP = tonumber(os.getenv("STOP_F") or "2700")
local log = io.open(OUT .. "/log.csv", "w")
log:write("frame,x,y,z,offroad,clock\n")
local function field(name)
  for _, p in pairs(m.ioport.ports) do if p.fields[name] then return p.fields[name] end end
end
local key, gas, whl = field("Key"), field("Gas Pedal"), field("Steering Wheel")
local CENTRE = whl and (whl.minvalue + whl.maxvalue) // 2 or 0
local f = 0
local DF, DT = string.match(os.getenv("DUMP") or "", "(%d+)-(%d+)"); DF, DT = tonumber(DF), tonumber(DT)
local dumpf
-- TARGET="x,z" (placement frame, game units) and TARGET_F: from that frame, steer at the target.
local TX, TZ = string.match(os.getenv("TARGET") or "", "(-?%d+),(-?%d+)")
TX, TZ = tonumber(TX), tonumber(TZ)
local TF = tonumber(os.getenv("TARGET_F") or "0")
local steer, lx, lz = CENTRE, nil, nil
local function wrap(a) return (a + math.pi) % (2 * math.pi) - math.pi end
emu.register_frame_done(function()
  f = f + 1
  -- rd.lua's AUTOSEL already turns the key (frames 480 and 840); it also un-reverses the gas,
  -- so full throttle is the field's top value.
  local ka = tonumber(os.getenv("KEY_AT") or "0")   -- extra key turn (the stock game reaches the grid later)
  if ka > 0 and key then if f == ka then key:set_value(1) elseif f == ka + 30 then key:set_value(0) end end
  if f >= 1060 then
    if gas then gas:set_value(gas.maxvalue) end
    local x, z = sp:read_i32(0x900044), sp:read_i32(0x90004C)
    local want = CENTRE
    if TX and f >= TF and lx and (x ~= lx or z ~= lz) then
      local hd = math.atan(x - lx, z - lz)                -- direction of travel (clockwise from +z)
      local err = wrap(math.atan(TX - x, TZ - z) - hd)    -- + = target to the right
      want = CENTRE + math.max(-500, math.min(500, err * 900))
    elseif TX and f >= TF then want = steer end
    steer = math.max(steer - 60, math.min(steer + 60, want))   -- under 127 a frame (the compact wheel is a counter)
    lx, lz = x, z
    if whl then whl:set_value(math.floor(steer)) end
  end
  if f >= 1000 then
    log:write(string.format("%d,%d,%d,%d,%d,%d\n", f, sp:read_i32(0x900044), sp:read_i32(0x900048),
      sp:read_i32(0x90004C), sp:read_u16(0x9016D2), sp:read_u32(0x9016F2)))
    if f % 10 == 0 then m.video:snapshot() end
  end
  -- DUMP="from-to": save RAM 0x900000-0x90FFFF each frame in that range to OUT/ram.bin (64 KB a frame)
  if DF and f >= DF and f <= DT then
    if not dumpf then dumpf = io.open(OUT .. "/ram.bin", "wb") end
    dumpf:write(sp:read_range(0x900000, 0x90FFFF, 8))
    if f == DT then dumpf:close() end
  end
  if f >= STOP then log:close(); m:exit() end
end)
