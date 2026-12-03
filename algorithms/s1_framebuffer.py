"""Section 1 - Pixel grid with a limited retro palette.

The whole game lives in a 400x300 grid of palette indices (a bytearray).
put_pixel() is the ONLY function that writes a coloured pixel, and every
other algorithm in this project ends up calling it.
"""

W, H = 400, 300

# Retro 16-colour palette (index -> RGB)
BLACK, DKGREEN, GRASS, GRASS2, ROAD, ROAD2, WHITE, RED = range(8)
YELLOW, ORANGE, CYAN, BLUE, PINK, SHADOW, OIL, LGRAY = range(8, 16)

PALETTE = [
    (15, 15, 25),     # 0 black
    (0, 82, 51),      # 1 dark green
    (0, 135, 81),     # 2 grass
    (0, 160, 95),     # 3 grass (light stripe)
    (80, 80, 92),     # 4 road
    (102, 102, 115),  # 5 road speckle
    (255, 255, 255),  # 6 white
    (255, 0, 77),     # 7 red
    (255, 236, 39),   # 8 yellow
    (255, 163, 0),    # 9 orange
    (41, 173, 255),   # 10 cyan
    (60, 70, 200),    # 11 blue
    (255, 119, 168),  # 12 pink
    (20, 24, 30),     # 13 shadow / skid
    (60, 30, 90),     # 14 oil
    (194, 195, 199),  # 15 light gray
]


class Framebuffer:
    def __init__(self, w=W, h=H, fill=0):
        self.w, self.h = w, h
        self.data = bytearray([fill]) * (w * h)

    def put_pixel(self, x, y, color):
        """Write one pixel. `color` is a palette index, or a function
        (x, y) -> index/None (used for patterns, None = skip the pixel)."""
        if 0 <= x < self.w and 0 <= y < self.h:
            if color.__class__ is not int:
                color = color(x, y)
                if color is None:
                    return
            self.data[y * self.w + x] = color

    def clear(self, color=0):
        self.data[:] = bytes([color]) * (self.w * self.h)

    def blit_rows(self, src, sx=0, sy=0, dx=0, dy=0, w=None, h=None):
        """Copy a window of an already-drawn buffer (camera / mini-map).
        It only moves pixels that were produced by put_pixel."""
        w = self.w if w is None else w
        h = self.h if h is None else h
        for row in range(h):
            s = (sy + row) * src.w + sx
            d = (dy + row) * self.w + dx
            self.data[d:d + w] = src.data[s:s + w]
