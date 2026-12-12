# iosb-converter

Minimal Python converter that turns Eighteeth NanoPix (Changzhou Sifary)
intraoral sensor `.iosb` files into PNG images.

![Converted intraoral radiograph](result.png)

## What it does
- Reads a NanoPix `.iosb` file.
- Decompresses the Zstandard payload.
- Extracts the 16-bit image frame, fixes the sensor readout order, and
  contrast-stretches it into an 8-bit PNG.

## Files
- `convert.py` — the converter (~20 lines)
- `requirements.txt` — dependencies (`zstandard`, `numpy`, `Pillow`)
- `20261208_141847.iosb` — sample input (produces `result.png`)
- `result.png` — sample output
- `LICENSE` — MIT

## Requirements
Python 3 with:
```
zstandard
numpy
Pillow
```

## Usage
```
pip install -r requirements.txt
python convert.py "path\to\image.iosb"
```
This writes `result.png` in the current folder.

## How it works
An `.iosb` file is a single Zstandard-compressed blob. Decompressed, it is a
988-byte header followed by two `1300 x 1800` little-endian `uint16` frames
(raw + processed). The converter:

1. Uses the first frame at offset `988`.
2. Reshapes it to `1300 x 1800` (height x width).
3. Rolls the rows by 418 columns to undo the NanoPix circular readout order.
4. Stretches contrast between the 1st and 99th percentiles and saves as PNG.

| Field | Value |
| --- | --- |
| Header size | 988 bytes |
| Image size | 1300 x 1800 |
| Pixel type | little-endian `uint16` |
| Row shift | 418 columns |
| Contrast | 1–99 percentile |

## Notes
Hardcoded for Eighteeth NanoPix 2 files; it is not a general DICOM or
other-sensor converter. The output matches the vendor `_thumbnail.jpg` previews.

## License
Released under the [MIT License](LICENSE).
