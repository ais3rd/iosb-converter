# iosb-converter

Minimal converter for Eighteeth NanoPix (Changzhou Sifary) intraoral sensor
`.iosb` files to PNG.

## Requirements

- Python 3
- Install dependencies:

```powershell
pip install -r requirements.txt
```

## Usage

```powershell
python convert.py "path\to\image.iosb"
```

This writes `result.png` in the current folder.

## How it works

- An `.iosb` file is a single Zstandard-compressed blob.
- It decompresses to a 988-byte header followed by two 1300x1800
  little-endian `uint16` frames (raw + processed).
- This tool uses the first frame, circularly shifts the rows by 418 columns
  (the NanoPix sensor readout order), and stretches contrast to 8-bit.
