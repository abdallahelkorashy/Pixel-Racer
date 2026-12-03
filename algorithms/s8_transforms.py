"""Section 8 - 2D transformations with 3x3 homogeneous matrices.

A point is (x, y, 1). compose(A, B, C) = A*B*C, so C is applied first.
"""
import math

IDENTITY = ((1, 0, 0), (0, 1, 0), (0, 0, 1))


def identity():
    return IDENTITY


def translate(tx, ty):
    return ((1, 0, tx), (0, 1, ty), (0, 0, 1))


def scale(sx, sy=None):
    return ((sx, 0, 0), (0, sx if sy is None else sy, 0), (0, 0, 1))


def rotate(theta):
    c, s = math.cos(theta), math.sin(theta)
    return ((c, -s, 0), (s, c, 0), (0, 0, 1))


def shear(shx=0.0, shy=0.0):
    return ((1, shx, 0), (shy, 1, 0), (0, 0, 1))


def reflect_y_axis():
    """Mirror left <-> right (x -> -x)."""
    return ((-1, 0, 0), (0, 1, 0), (0, 0, 1))


def matmul(a, b):
    return tuple(tuple(sum(a[i][k] * b[k][j] for k in range(3)) for j in range(3))
                 for i in range(3))


def compose(*mats):
    m = IDENTITY
    for x in mats:
        m = matmul(m, x)
    return m


def reflect_about_vertical_line(x0):
    """Mirror around the line x = x0: T(x0) * Reflect * T(-x0)."""
    return compose(translate(x0, 0), reflect_y_axis(), translate(-x0, 0))


def apply(m, p):
    x, y = p
    return (m[0][0] * x + m[0][1] * y + m[0][2],
            m[1][0] * x + m[1][1] * y + m[1][2])


def apply_all(m, pts):
    return [apply(m, p) for p in pts]


def shear_framebuffer(fb, k):
    """Horizontal shear of the finished frame around its middle row:
    x' = x + k*(y - h/2). Used as the impact 'camera shake'."""
    w, h = fb.w, fb.h
    for y in range(h):
        s = max(1 - w, min(w - 1, int(round(k * (y - h / 2)))))
        if s:                                    # shift the row, filling with its edge pixel
            row = fb.data[y * w:(y + 1) * w]
            fb.data[y * w:(y + 1) * w] = (bytes([row[0]]) * s + row[:w - s] if s > 0
                                          else row[-s:] + bytes([row[-1]]) * -s)
