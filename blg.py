import pygame
import sys

def bresenham_line(x0, y0, x1, y1):
    points = []

    dx = abs(x1 - x0)
    dy = abs(y1 - y0)

    sx = 1 if x0 < x1 else -1
    sy = 1 if y0 < y1 else -1

    err = dx - dy

    while True:
        points.append((x0, y0))

        if x0 == x1 and y0 == y1:
            break

        e2 = 2 * err

        if e2 > -dy:
            err -= dy
            x0 += sx

        if e2 < dx:
            err += dx
            y0 += sy

    return points


def draw_points(points):
    pygame.init()
    screen = pygame.display.set_mode((600, 500))
    pygame.display.set_caption("Bresenham Line Drawing")

    screen.fill((0, 0, 0))

    # Draw green pixels
    for p in points:
        screen.set_at(p, (0, 255, 0))

    pygame.display.update()

    running = True
    while running:
        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                running = False

    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    # Example:
    x0, y0 = 50, 50
    x1, y1 = 300, 200

    pts = bresenham_line(x0, y0, x1, y1)

    print("=== Bresenham Line Points ===")
    for p in pts:
        print(p)

    draw_points(pts)
