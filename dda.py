import pygame
import sys

def dda_line_points(x1, y1, x2, y2):
    dx = x2 - x1
    dy = y2 - y1

    steps = max(abs(dx), abs(dy))
    x_inc = dx / steps
    y_inc = dy / steps

    x = x1
    y = y1

    points = []
    for _ in range(steps + 1):
        points.append((round(x), round(y)))
        x += x_inc
        y += y_inc

    return points

def draw_axes(screen, width, height, step=50):
    # Draw X and Y axes
    pygame.draw.line(screen, (255, 255, 255), (0, height//2), (width, height//2), 2)  # X-axis
    pygame.draw.line(screen, (255, 255, 255), (width//2, 0), (width//2, height), 2)  # Y-axis

    font = pygame.font.SysFont(None, 20)

    # Draw X-axis ticks and labels
    for x in range(0, width, step):
        pygame.draw.line(screen, (255, 255, 255), (x, height//2 - 5), (x, height//2 + 5))
        label = font.render(str(x - width//2), True, (255, 255, 255))
        screen.blit(label, (x - 10, height//2 + 8))

    # Draw Y-axis ticks and labels
    for y in range(0, height, step):
        pygame.draw.line(screen, (255, 255, 255), (width//2 - 5, y), (width//2 + 5, y))
        label = font.render(str(height//2 - y), True, (255, 255, 255))
        screen.blit(label, (width//2 + 8, y - 5))

def draw_line_graphics(points, width=600, height=500):
    pygame.init()
    screen = pygame.display.set_mode((width, height))
    pygame.display.set_caption("DDA Line Drawing with Axes")
    screen.fill((0, 0, 0))

    draw_axes(screen, width, height)

    # draw line points
    for p in points:
        # convert coordinates to Pygame screen coordinates
        x = p[0] + width//2
        y = height//2 - p[1]  # flip y-axis
        screen.set_at((x, y), (0, 255, 0))  # green color

    pygame.display.update()

    # keep window open
    running = True
    while running:
        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                running = False

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    x1, y1 = -100, -50
    x2, y2 = 200, 150

    points = dda_line_points(x1, y1, x2, y2)
    print("=== DDA Points ===")
    for p in points:
        print(p)

    draw_line_graphics(points)
