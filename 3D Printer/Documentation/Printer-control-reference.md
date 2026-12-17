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
