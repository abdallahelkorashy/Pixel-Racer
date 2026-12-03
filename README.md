# Pixel Racer

A top-down racing game where **every pixel is drawn by our own course algorithms** through one function, `put_pixel()`.
Pygame is used only for: the window, the frame clock, the keyboard, and showing the finished 400x300 buffer scaled 2x.
It never draws a line, circle, polygon or text.

## Screenshots

![Boost and speed](assets/boost.png)

![Impact with rivals](assets/impact.png)

![Finish screen after 3 laps](assets/finish.png)

## Demo video

[Watch the demo (autopilot run, 19 s)](assets/demo.mp4)

## Run (Windows)

1. Install Python 3.9+ from python.org (tick "Add Python to PATH").
2. Open cmd in this folder and run:

```
pip install pygame
python main.py
```

(or just double-click `run.bat`). Add `--autopilot` to watch the car drive itself: `python main.py --autopilot`.

## Controls

| Key | Action |
| --- | --- |
| Up / W | Accelerate |
| Down / S | Brake / reverse |
| Left / Right (A / D) | Steer |
| G | Ghost car on/off |
| M | Mini-map on/off |
| R | Restart |
| Esc | Quit |

Goal: finish 3 laps. Drive over the yellow **boost pads**, avoid **bombs** (slow you down, -50 score) and **oil** (spins you out). Grass slows you down. Hitting rivals or walls shakes the screen.

## Where each algorithm is used

| Section | Algorithm | File | On screen |
| --- | --- | --- | --- |
| 1 | Pixel grid + palette, `put_pixel` | `algorithms/s1_framebuffer.py` | 400x300 grid, 16 retro colours, everything |
| 2 | Bresenham line | `algorithms/s2_lines.py` | Dashed centre line, checkered start/finish line, outer wall, speedometer ticks and needle, bomb fuses, boost bar frame, mini-map border |
| 2 | DDA line | `algorithms/s2_lines.py` | Boost speed streaks behind the car, needle tail, mini-map camera rectangle |
| 3 | Midpoint circle | `algorithms/s3_circle.py` | Car wheels, oil spots and bombs, speedometer dial, bushes, mini-map car dots |
| 4 | Midpoint ellipse | `algorithms/s4_ellipse.py` | Oval track edges (red/white curbs), car shadow, skid marks, pond |
| 7 | Scan-line polygon fill | `algorithms/s7_scanline_fill.py` | Car body, cabin, stripe, rival cars, grass, road, boost pads, boost bar, mini-map |
| 8 | Transformations (3x3 matrices) | `algorithms/s8_transforms.py` | see below |

### Section 8 in detail

| Transformation | Where |
| --- | --- |
| Rotation (about the car centre) | Steering: `rotate(heading)` in `game/car.py`; rotated boost pads and rival cars; speedometer needle and ticks |
| Translation | Car moves along its heading every frame (`Game.update`), camera follows the car |
| Scaling | Car grows 1.25x while boosting, boost pads pulse, boost bar width, whole mini-map at 0.2 (`game/minimap.py`) |
| Reflection | Ghost car = your car mirrored across the track's vertical axis (`reflect_about_vertical_line`), drawn dithered |
| Shearing | Car leans (shear in car space) and the whole frame shakes (`shear_framebuffer`) when you hit something |

## Code layout

```
main.py                       window, loop, keyboard
algorithms/  s1..s8           the course algorithms (nothing else draws)
game/track.py                 track geometry and the static world layer
game/car.py                   car polygons + matrix placement
game/game.py                  physics, laps, obstacles, render order
game/hud.py, minimap.py, font.py   HUD, mini-map, 3x5 pixel font
record_demo.py                optional: renders demo.mp4 (needs ffmpeg)
```

Note: the static track is drawn once into a bigger buffer with our algorithms, and the camera copies a 400x300 window of it each frame (a plain memory copy of pixels our algorithms already produced).

## بالعربي
كل حاجة في اللعبة بتترسم من `put_pixel()` بس عن طريق الخوارزميات بتاعة الكورس. الجدول فوق بيقول كل خوارزمية متستخدمة فين على الشاشة وفي أنهي ملف. للتشغيل: `pip install pygame` وبعدين `python main.py`.
