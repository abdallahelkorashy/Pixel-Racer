"""Section 1 - Pixel grid with a limited retro palette.

The whole game lives in a 400x300 grid of palette indices (a bytearray).
put_pixel() is the ONLY function that writes a coloured pixel, and every
other algorithm in this project ends up calling it.
"""

W, H = 400, 300

# Retro 16-colour palette: each name below is its index into PALETTE
BLACK, DKGREEN, GRASS, GRASS2, ROAD, ROAD2, WHITE, RED = range(8)
YELLOW, ORANGE, CYAN, BLUE, PINK, SHADOW, OIL, LGRAY = range(8, 16)

PALETTE = [(15, 15, 25), (0, 82, 51), (0, 135, 81), (0, 160, 95),
           (80, 80, 92), (102, 102, 115), (255, 255, 255), (255, 0, 77),
           (255, 236, 39), (255, 163, 0), (41, 173, 255), (60, 70, 200),
           (255, 119, 168), (20, 24, 30), (60, 30, 90), (194, 195, 199)]


class Framebuffer:
    def __init__(self, w=W, h=H, fill=0):
        self.w, self.h = w, h
        self.data = bytearray([fill]) * (w * h)

    def put_pixel(self, x, y, color):
        """Write one pixel. `color` is a palette index, or a function
        (x, y) -> index/None (used for patterns, None = skip the pixel)."""
        if not (0 <= x < self.w and 0 <= y < self.h):
            return
        if type(color) is not int:
            color = color(x, y)
            if color is None:
                return
        self.data[y * self.w + x] = color

    def blit_rows(self, src, sx=0, sy=0, dx=0, dy=0, w=None, h=None):
        """Copy a window of an already-drawn buffer (camera / mini-map).
        It only moves pixels that were produced by put_pixel."""
        w, h = (self.w if w is None else w), (self.h if h is None else h)
        for row in range(h):
            s, d = (sy + row) * src.w + sx, (dy + row) * self.w + dx
            self.data[d:d + w] = src.data[s:s + w]
