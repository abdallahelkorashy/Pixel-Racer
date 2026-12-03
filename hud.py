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


def draw_speedometer(fb, speed_px):
    kmh = abs(speed_px) * 1.1
    cx, cy = DIAL_C
    midpoint_circle(fb, cx, cy, DIAL_R, SHADOW, filled=True)       # Midpoint circle
    midpoint_circle(fb, cx, cy, DIAL_R, LGRAY)
    midpoint_circle(fb, cx, cy, DIAL_R + 1, BLACK)
    for i in range(11):                                            # ticks
        ang = math.radians(135 + 27 * i)
        T = compose(translate(cx, cy), rotate(ang))
        r_in = DIAL_R - (6 if i % 5 == 0 else 3)
        a, b = apply(T, (r_in, 0)), apply(T, (DIAL_R - 1, 0))
        bresenham_line(fb, a[0], a[1], b[0], b[1], RED if i >= 9 else WHITE)
    ang = math.radians(135 + 270 * min(kmh / KMH_MAX, 1.0))        # needle
    T = compose(translate(cx, cy), rotate(ang))
    tip, tail = apply(T, (DIAL_R - 4, 0)), apply(T, (-5, 0))
    bresenham_line(fb, cx, cy, tip[0], tip[1], YELLOW)
    dda_line(fb, cx, cy, tail[0], tail[1], ORANGE)
    midpoint_circle(fb, cx, cy, 2, WHITE, filled=True)
    s = str(int(kmh))
    draw_text(fb, cx - text_width(s) // 2, cy + 9, s, WHITE)


def draw_boost_bar(fb, frac):
    x, y, w, h = 4, H - 11, 60, 7
    draw_text(fb, x, y - 8, "BOOST", ORANGE, shadow=BLACK)
    fill_polygon(fb, [(x, y), (x + w, y), (x + w, y + h), (x, y + h)], SHADOW)
    # Scaling transform: unit bar scaled horizontally by the boost fraction
    S = compose(translate(x, y), scale(max(frac, 0) * w, h))
    if frac > 0:
        fill_polygon(fb, apply_all(S, [(0, 0), (1, 0), (1, 1), (0, 1)]), ORANGE)
    for a, b in (((x, y), (x + w, y)), ((x + w, y), (x + w, y + h)),
                 ((x + w, y + h), (x, y + h)), ((x, y + h), (x, y))):
        bresenham_line(fb, a[0], a[1], b[0], b[1], WHITE)


def draw_hud(fb, g):
    draw_text(fb, 4, 4, "LAP %d/%d" % (min(g.laps_done + 1, g.LAPS), g.LAPS), WHITE, 1, BLACK)
    draw_text(fb, 4, 12, "SCORE %d" % g.score, YELLOW, 1, BLACK)
    draw_text(fb, 4, 20, "TIME %.1f" % g.race_time, LGRAY, 1, BLACK)
    draw_speedometer(fb, g.v)
    draw_boost_bar(fb, g.boost_t / g.BOOST_TIME)
    if g.clock < 3.0 and not g.finished:
        s = "ARROWS = DRIVE"
        draw_text(fb, (W - text_width(s, 2)) // 2, 120, s, WHITE, 2, BLACK)
    if g.finished:
        s = "FINISH!"
        draw_text(fb, (W - text_width(s, 3)) // 2, 105, s, YELLOW, 3, BLACK)
        s = "SCORE %d  TIME %.1f" % (g.score, g.race_time)
        draw_text(fb, (W - text_width(s, 1)) // 2, 130, s, WHITE, 1, BLACK)
        s = "R = RESTART"
        draw_text(fb, (W - text_width(s, 1)) // 2, 140, s, LGRAY, 1, BLACK)
