"""Car model: polygons in local space, placed with transformation matrices."""
import math
from algorithms.s1_framebuffer import *
from algorithms.s3_circle import midpoint_circle
from algorithms.s4_ellipse import midpoint_ellipse
from algorithms.s7_scanline_fill import fill_polygon
from algorithms.s8_transforms import *

BODY = [(-12, -6), (8, -6), (13, -3), (13, 3), (8, 6), (-12, 6)]
STRIPE = [(-12, -1), (11, -1), (11, 1), (-12, 1)]
CABIN = [(-6, -4), (2, -4), (5, -2), (5, 2), (2, 4), (-6, 4)]
SPOILER = [(-14, -7), (-11, -7), (-11, 7), (-14, 7)]
WHEELS = [(7, -7), (7, 7), (-8, -7), (-8, 7)]


def dither(c):
    """Checker pattern colour used for the see-through ghost car."""
    return lambda x, y: c if (x + y) & 1 else None


def draw_car(fb, x, y, heading, cam, body, cabin, scale_f=1.0, shear_x=0.0,
             pre=None, ghost=False):
    """Local car space -> Scale -> Shear -> Rotate(heading, about the car
    centre) -> Translate to world -> (Reflect) -> camera translate."""
    pre = pre or identity()
    view = compose(translate(-cam[0], -cam[1]), pre)
    M = compose(view, translate(x, y), rotate(heading), scale(scale_f), shear(shear_x, 0))
    col = (lambda c: dither(c)) if ghost else (lambda c: c)
    # Midpoint ellipse: shadow below the car (axis-aligned, sized by heading)
    if not ghost:
        sx, sy = apply(view, (x + 3, y + 4))
        c, s = abs(math.cos(heading)), abs(math.sin(heading))
        midpoint_ellipse(fb, sx, sy, (14 * c + 8 * s) * scale_f, (14 * s + 8 * c) * scale_f,
                         SHADOW, filled=True)
    # Midpoint circle: wheels
    for w in WHEELS:
        px, py = apply(M, w)
        midpoint_circle(fb, px, py, 3 * scale_f, col(BLACK), filled=True)
        if not ghost:
            fb.put_pixel(int(round(px)), int(round(py)), LGRAY)
    # Scan-line fill: car body polygons
    fill_polygon(fb, apply_all(M, SPOILER), col(BLACK))
    fill_polygon(fb, apply_all(M, BODY), col(body))
    fill_polygon(fb, apply_all(M, STRIPE), col(WHITE))
    fill_polygon(fb, apply_all(M, CABIN), col(cabin))
    if not ghost:
        for hl in ((12, -3), (12, 3)):
            px, py = apply(M, hl)
            fb.put_pixel(int(round(px)), int(round(py)), YELLOW)
