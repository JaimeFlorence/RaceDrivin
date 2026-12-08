-- Run crash_test.lua, plus: log every write of a nonzero value to TAP addresses (with the CPU's PC),
-- and at DASM_F have MAME's debugger write the 68010 program's disassembly to OUT/main.asm.
dofile(os.getenv("CRASH_LUA"))
local m = manager.machine
local cpu = m.devices[":mainpcb:maincpu"]
local sp = cpu.spaces["program"]
local OUT = os.getenv("OUT") or "."
local tl = io.open(OUT .. "/tap.txt", "w")
local frame = 0
local taps = {}
for a in string.gmatch(os.getenv("TAP") or "", "0x(%x+)") do
  local addr = tonumber(a, 16)
  taps[#taps + 1] = sp:install_write_tap(addr, addr + 1, "tap" .. a, function(offset, data, mask)
    if data ~= 0 then
      tl:write(string.format("frame %d  write 0x%06X = 0x%04X (mask %04X)  PC %06X\n", frame, offset, data, mask,
                             cpu.state["PC"].value)); tl:flush()
    end
  end)
end
local DASM_F = tonumber(os.getenv("DASM_F") or "0")
emu.register_frame_done(function()
  frame = frame + 1
  if frame == DASM_F then
    local ok, err = pcall(function()
      m.debugger:command("dasm " .. OUT .. "/main.asm,0,0x90000,0,:mainpcb:maincpu")
    end)
    tl:write("dasm: " .. tostring(ok) .. " " .. tostring(err) .. "\n"); tl:flush()
  end
end)
