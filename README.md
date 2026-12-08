# Color Exe Online

A Windows PyQt5 desktop application for color-based screen detection with
Arduino serial output. Detects purple-tinted pixels in a configurable screen
region and sends movement data to an Arduino over a COM port.

## Features

- Multiple detection modes (Mode 1, Mode 2, Sniper) with per-mode FOV, speed,
  head offset, and recoil compensation settings
- Assist mode with independent FOV and sensitivity
- Hotkeys: F1–F3 switch modes, F4 opens settings tab, End toggles window visibility
- Configurable hold key (mouse buttons, Shift, Alt, Ctrl, Caps Lock)
- Auto-shoot option in Sniper mode
- Settings saved to `config.ini`

## Requirements

- Python 3.7+
- Windows (uses `win32api`, `winsound`, `keyboard`)
- Arduino connected via USB serial at 115200 baud

Install dependencies:

```
pip install PyQt5 mss Pillow pyserial keyboard pywin32
```

## Running

```
cd src
python main.py
```

`config.ini` is read from the working directory.

## Serial Protocol

The application sends 3 bytes to the Arduino at 115200 baud:

| Byte | Meaning |
|------|---------|
| 0    | Signed 8-bit relative X movement (encoded as unsigned byte) |
| 1    | Signed 8-bit relative Y movement (encoded as unsigned byte) |
| 2    | Action: `0` = move only, `1` = left click |

## Configuration

Settings are stored in `config.ini` with sections for MODE1, MODE2, SNIPER,
ASSIST, and SETTINGS. The UI updates and saves all values automatically.

## License

MIT
