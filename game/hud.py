"""HUD: speedometer (circle + Bresenham ticks + needle), text, boost bar."""
import math
from algorithms.s1_framebuffer import *
from algorithms.s2_lines import bresenham_line, dda_line
from algorithms.s3_circle import midpoint_circle
from algorithms.s7_scanline_fill import fill_polygon
from algorithms.s8_transforms import *
from game.font import draw_text, text_width

DIAL_R = 26
DIAL_C = (W - 32, H - 32)
KMH_MAX = 220.0


def stroke_rect(fb, x, y, w, h, color):
    """Rectangle outline, four Bresenham lines."""
    for a, b in (((x, y), (x + w, y)), ((x + w, y), (x + w, y + h)),
                 ((x + w, y + h), (x, y + h)), ((x, y + h), (x, y))):
        bresenham_line(fb, *a, *b, color)


def draw_speedometer(fb, speed_px):
    kmh = abs(speed_px) * 1.1
    cx, cy = DIAL_C
    midpoint_circle(fb, cx, cy, DIAL_R, SHADOW, filled=True)       # Midpoint circle
    midpoint_circle(fb, cx, cy, DIAL_R, LGRAY)
    midpoint_circle(fb, cx, cy, DIAL_R + 1, BLACK)
    for i in range(11):                                            # Bresenham ticks
        T = compose(translate(cx, cy), rotate(math.radians(135 + 27 * i)))
        bresenham_line(fb, *apply(T, (DIAL_R - (6 if i % 5 == 0 else 3), 0)),
                       *apply(T, (DIAL_R - 1, 0)), RED if i >= 9 else WHITE)
    T = compose(translate(cx, cy), rotate(math.radians(135 + 270 * min(kmh / KMH_MAX, 1.0))))
    bresenham_line(fb, cx, cy, *apply(T, (DIAL_R - 4, 0)), YELLOW)   # needle
    dda_line(fb, cx, cy, *apply(T, (-5, 0)), ORANGE)                 # needle tail
    midpoint_circle(fb, cx, cy, 2, WHITE, filled=True)
    s = str(int(kmh))
    draw_text(fb, cx - text_width(s) // 2, cy + 9, s, WHITE)


def draw_boost_bar(fb, frac):
    x, y, w, h = 4, H - 11, 60, 7
    draw_text(fb, x, y - 8, "BOOST", ORANGE, shadow=BLACK)
    fill_polygon(fb, [(x, y), (x + w, y), (x + w, y + h), (x, y + h)], SHADOW)
    if frac > 0:
        # Scaling transform: the unit square scaled to the boost fraction
        S = compose(translate(x, y), scale(frac * w, h))
        fill_polygon(fb, apply_all(S, [(0, 0), (1, 0), (1, 1), (0, 1)]), ORANGE)
    stroke_rect(fb, x, y, w, h, WHITE)


def draw_hud(fb, g):
    draw_text(fb, 4, 4, "LAP %d/%d" % (min(g.laps_done + 1, g.LAPS), g.LAPS), WHITE, 1, BLACK)
    draw_text(fb, 4, 12, "SCORE %d" % g.score, YELLOW, 1, BLACK)
    draw_text(fb, 4, 20, "TIME %.1f" % g.race_time, LGRAY, 1, BLACK)
    draw_speedometer(fb, g.v)
    draw_boost_bar(fb, g.boost_t / g.BOOST_TIME)
    if g.clock < 3.0 and not g.finished:
        s = "ARROWS = DRIVE"
        draw_text(fb, (W - text_width(s, 2)) // 2, 120, s, WHITE, 2, BLACK)
    if g.finished:                                  # FINISH screen
        for s, y, c, sc in (("FINISH!", 105, YELLOW, 3),
                            ("SCORE %d  TIME %.1f" % (g.score, g.race_time), 130, WHITE, 1),
                            ("R = RESTART", 140, LGRAY, 1)):
            draw_text(fb, (W - text_width(s, sc)) // 2, y, s, c, sc, BLACK)
