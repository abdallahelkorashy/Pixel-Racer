"""Pixel Racer - top-down racer built only from the course algorithms.

Pygame is used ONLY for: the window, the frame clock, keyboard input, and
showing the finished pixel buffer (scaled 2x). Every pixel in the buffer is
written by put_pixel() through our own algorithms.
"""
import sys
import pygame
from algorithms.s1_framebuffer import PALETTE, W, H, Framebuffer
from game.game import Game, Input

SCALE = 2


def main():
    pygame.init()
    pygame.display.set_caption("Pixel Racer")
    screen = pygame.display.set_mode((W * SCALE, H * SCALE))
    clock = pygame.time.Clock()
    print("Building track...")
    game = Game(autopilot="--autopilot" in sys.argv)
    fb = Framebuffer(W, H)
    surf = pygame.image.frombuffer(fb.data, (W, H), "P")
    surf.set_palette(PALETTE)
    running = True
    while running:
        dt = min(clock.tick(60) / 1000.0, 0.05)
        for e in pygame.event.get():                       # Esc quits, G/M/R toggle
            if e.type == pygame.QUIT:
                running = False
            elif e.type == pygame.KEYDOWN:
                if e.key == pygame.K_ESCAPE:
                    running = False
                elif e.key == pygame.K_g:
                    game.ghost_on = not game.ghost_on
                elif e.key == pygame.K_m:
                    game.map_on = not game.map_on
                elif e.key == pygame.K_r:
                    game.reset()
        k = pygame.key.get_pressed()                       # arrows or WASD
        game.update(dt, Input(k[pygame.K_UP] or k[pygame.K_w], k[pygame.K_DOWN] or k[pygame.K_s],
                              k[pygame.K_LEFT] or k[pygame.K_a],
                              k[pygame.K_RIGHT] or k[pygame.K_d]))
        game.render(fb)
        screen.blit(pygame.transform.scale(surf.convert(), (W * SCALE, H * SCALE)), (0, 0))
        pygame.display.flip()
    pygame.quit()


if __name__ == "__main__":
    main()
