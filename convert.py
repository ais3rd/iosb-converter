import sys

import zstandard
import numpy as np
from PIL import Image

path = sys.argv[1]

data = open(path, "rb").read()
raw = zstandard.ZstdDecompressor().decompress(data)

pixels = np.frombuffer(raw[988:988 + 4680000], dtype="<u2").reshape(1300, 1800)

pixels = np.roll(pixels, 418, axis=1)

lo, hi = np.percentile(pixels, [1, 99])
img = (np.clip(pixels, lo, hi) - lo) / (hi - lo) * 255

Image.fromarray(img.astype("uint8")).save("result.png")
print("saved result.png")
