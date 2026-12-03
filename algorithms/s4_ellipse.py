"""Section 4 - Midpoint ellipse algorithm (two regions)."""


def midpoint_ellipse(fb, cx, cy, rx, ry, color, filled=False):
    cx, cy = int(round(cx)), int(round(cy))
    rx, ry = max(1, int(round(rx))), max(1, int(round(ry)))

    def plot4(x, y):                       # 4-way symmetry
        if filled:                         # fill = span between the two mirrored points
            for px in range(cx - x, cx + x + 1):
                fb.put_pixel(px, cy + y, color)
                fb.put_pixel(px, cy - y, color)
        else:
            for sx in (1, -1):
                for sy in (1, -1):
                    fb.put_pixel(cx + sx * x, cy + sy * y, color)

    rx2, ry2 = rx * rx, ry * ry
    x, y, dx, dy = 0, ry, 0, 2 * rx * rx * ry
    # Region 1: slope magnitude < 1 (step in x)
    d1 = ry2 - rx2 * ry + 0.25 * rx2
    while dx < dy:
        plot4(x, y)
        x, dx = x + 1, dx + 2 * ry2
        if d1 < 0:
            d1 += dx + ry2
        else:
            y, dy = y - 1, dy - 2 * rx2
            d1 += dx - dy + ry2
    # Region 2: slope magnitude >= 1 (step in y)
    d2 = ry2 * (x + 0.5) ** 2 + rx2 * (y - 1) ** 2 - rx2 * ry2
    while y >= 0:
        plot4(x, y)
        y, dy = y - 1, dy - 2 * rx2
        if d2 > 0:
            d2 += rx2 - dy
        else:
            x, dx = x + 1, dx + 2 * ry2
            d2 += dx - dy + rx2
