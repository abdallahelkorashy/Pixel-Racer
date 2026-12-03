"""Mini-map: the same algorithms, with a Scaling transform of 0.2."""
import math
from algorithms.s1_framebuffer import *
from algorithms.s2_lines import bresenham_line, dda_line
from algorithms.s3_circle import midpoint_circle
from algorithms.s7_scanline_fill import fill_polygon
from algorithms.s8_transforms import *
from game.track import *

SCALE = 0.2
MW, MH = int(WORLD_W * SCALE), int(WORLD_H * SCALE)
M = scale(SCALE, SCALE)


def build_minimap_layer():
    fb = Framebuffer(MW, MH, SHADOW)
    fill_polygon(fb, apply_all(M, [(0, 0), (WORLD_W, 0), (WORLD_W, WORLD_H), (0, WORLD_H)]), DKGREEN)
    fill_polygon(fb, apply_all(M, ellipse_points(CX, CY, OUT[0], OUT[1], 96)), ROAD2)
    fill_polygon(fb, apply_all(M, ellipse_points(CX, CY, INN[0], INN[1], 96)), DKGREEN)
    (x0, y0), (x1, y1) = apply(M, (CX, START_Y0)), apply(M, (CX, START_Y1))
    bresenham_line(fb, x0, y0, x1, y1, WHITE)
    return fb


def draw_minimap(fb, layer, game, x0, y0):
    fb.blit_rows(layer, 0, 0, x0, y0, MW, MH)
    place = translate(x0, y0)
    T = compose(place, M)
    # camera view rectangle (DDA lines)
    cx, cy = game.cam
    corners = apply_all(T, [(cx, cy), (cx + W, cy), (cx + W, cy + H), (cx, cy + H)])
    for i in range(4):
        (ax, ay), (bx, by) = corners[i], corners[(i + 1) % 4]
        dda_line(fb, ax, ay, bx, by, CYAN)
    for r in game.rivals:
        px, py = apply(T, (r["x"], r["y"]))
        midpoint_circle(fb, px, py, 1, RED, filled=True)
    px, py = apply(T, (game.x, game.y))
    midpoint_circle(fb, px, py, 2, YELLOW if int(game.clock * 6) % 2 == 0 else WHITE, filled=True)
    for a, b in (((0, 0), (MW, 0)), ((MW, 0), (MW, MH)), ((MW, MH), (0, MH)), ((0, MH), (0, 0))):
        bresenham_line(fb, x0 + a[0] - (a[0] == MW), y0 + a[1] - (a[1] == MH),
                       x0 + b[0] - (b[0] == MW), y0 + b[1] - (b[1] == MH), WHITE)
