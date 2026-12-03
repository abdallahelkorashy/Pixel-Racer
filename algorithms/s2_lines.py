"""Section 2 - Line drawing: DDA and Bresenham."""


def dda_line(fb, x0, y0, x1, y1, color):
    """DDA: step along the longer axis, add a fixed float increment."""
    steps = int(max(abs(x1 - x0), abs(y1 - y0)))
    if steps == 0:
        fb.put_pixel(int(round(x0)), int(round(y0)), color)
        return
    xinc, yinc = (x1 - x0) / steps, (y1 - y0) / steps
    x, y = float(x0), float(y0)
    for _ in range(steps + 1):
        fb.put_pixel(int(round(x)), int(round(y)), color)
        x, y = x + xinc, y + yinc


def bresenham_points(x0, y0, x1, y1):
    """The Bresenham loop: integer-only error term, all octants.
    Yields every pixel of the line, in order."""
    x0, y0, x1, y1 = int(round(x0)), int(round(y0)), int(round(x1)), int(round(y1))
    dx, dy = abs(x1 - x0), -abs(y1 - y0)
    sx, sy = (1 if x0 < x1 else -1), (1 if y0 < y1 else -1)
    err = dx + dy
    while True:
        yield x0, y0
        if x0 == x1 and y0 == y1:
            return
        e2 = 2 * err
        if e2 >= dy:
            err += dy
            x0 += sx
        if e2 <= dx:
            err += dx
            y0 += sy


def bresenham_line(fb, x0, y0, x1, y1, color):
    """Solid line: draw every pixel the Bresenham loop yields."""
    for x, y in bresenham_points(x0, y0, x1, y1):
        fb.put_pixel(x, y, color)
