"""Section 3 - Midpoint circle algorithm."""


def midpoint_circle(fb, cx, cy, r, color, filled=False):
    cx, cy, r = int(round(cx)), int(round(cy)), int(round(r))
    if r <= 0:
        fb.put_pixel(cx, cy, color)
        return
    x, y = 0, r
    d = 1 - r                      # decision variable at the first midpoint
    while x <= y:
        if filled:                 # fill = horizontal spans between mirrored points
            for px in range(cx - x, cx + x + 1):
                fb.put_pixel(px, cy + y, color)
                fb.put_pixel(px, cy - y, color)
            for px in range(cx - y, cx + y + 1):
                fb.put_pixel(px, cy + x, color)
                fb.put_pixel(px, cy - x, color)
        else:                      # 8-way symmetry
            for px, py in ((x, y), (y, x), (-x, y), (-y, x),
                           (x, -y), (y, -x), (-x, -y), (-y, -x)):
                fb.put_pixel(cx + px, cy + py, color)
        if d < 0:
            d += 2 * x + 3
        else:
            d += 2 * (x - y) + 5
            y -= 1
        x += 1
