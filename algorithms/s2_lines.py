"""Section 2 - Line drawing: DDA and Bresenham."""


def dda_line(fb, x0, y0, x1, y1, color):
    """DDA: step along the longer axis, add a fixed float increment."""
    dx, dy = x1 - x0, y1 - y0
    steps = int(max(abs(dx), abs(dy)))
    if steps == 0:
        fb.put_pixel(int(round(x0)), int(round(y0)), color)
        return
    xinc, yinc = dx / steps, dy / steps
    x, y = float(x0), float(y0)
    for _ in range(steps + 1):
        fb.put_pixel(int(round(x)), int(round(y)), color)
        x += xinc
        y += yinc


def bresenham_line(fb, x0, y0, x1, y1, color):
    """Bresenham: integer-only error term, all octants."""
    x0, y0, x1, y1 = int(round(x0)), int(round(y0)), int(round(x1)), int(round(y1))
    dx, dy = abs(x1 - x0), -abs(y1 - y0)
    sx = 1 if x0 < x1 else -1
    sy = 1 if y0 < y1 else -1
    err = dx + dy
    while True:
        fb.put_pixel(x0, y0, color)
        if x0 == x1 and y0 == y1:
            break
        e2 = 2 * err
        if e2 >= dy:
            err += dy
            x0 += sx
        if e2 <= dx:
            err += dx
            y0 += sy


def bresenham_dashed(fb, x0, y0, x1, y1, color, dash=4, gap=4):
    """Dashed Bresenham line (draw `dash` pixels, skip `gap` pixels)."""
    x0, y0, x1, y1 = int(round(x0)), int(round(y0)), int(round(x1)), int(round(y1))
    dx, dy = abs(x1 - x0), -abs(y1 - y0)
    sx = 1 if x0 < x1 else -1
    sy = 1 if y0 < y1 else -1
    err = dx + dy
    n = 0
    while True:
        if n % (dash + gap) < dash:
            fb.put_pixel(x0, y0, color)
        n += 1
        if x0 == x1 and y0 == y1:
            break
        e2 = 2 * err
        if e2 >= dy:
            err += dy
            x0 += sx
        if e2 <= dx:
            err += dx
            y0 += sy
