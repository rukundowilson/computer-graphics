import pygame

# Function to plot the 8 symmetric points of a circle
def plot_circle_points(screen, xc, yc, x, y, color):
    """
    Plots the 8 symmetric points for a circle at (xc, yc) with current offsets (x, y).
    Args:
        screen: Pygame screen to draw on
        xc, yc: Circle center coordinates
        x, y: Current offsets from the center
        color: Color of the pixels
    """
    # List of 8 symmetric points around the circle
    points = [
        (xc + x, yc + y),
        (xc - x, yc + y),
        (xc + x, yc - y),
        (xc - x, yc - y),
        (xc + y, yc + x),
        (xc - y, yc + x),
        (xc + y, yc - x),
        (xc - y, yc - x)
    ]
    
    # Draw each point and print its coordinates
    for px, py in points:
        print(f"({px}, {py})")
        # Multiply by 20 to scale for visibility
        pygame.draw.rect(screen, color, (px * 20, py * 20, 20, 20))

# Bresenham's Circle Drawing Algorithm
def draw_circle(screen, xc, yc, r, color):
    """
    Implements Bresenham's Circle Algorithm to draw a circle.
    Args:
        screen: Pygame screen to draw on
        xc, yc: Circle center
        r: Radius of the circle
        color: Color of the circle
    """
    x = 0
    y = r
    d = 3 - 2 * r  # Decision parameter
    print("\nBresenham Circle Pixel Points:")

    # Loop until x surpasses y
    while x <= y:
        # Plot the symmetric points
        plot_circle_points(screen, xc, yc, x, y, color)
        
        # Update decision parameter and coordinates
        if d < 0:
            # Midpoint is inside the circle
            d = d + 4 * x + 6
        else:
            # Midpoint is outside or on the circle
            d = d + 4 * (x - y) + 10
            y -= 1
        x += 1

# Main program
def main():
    # Initialize Pygame
    pygame.init()
    
    # Set screen size
    width, height = 400, 400
    screen = pygame.display.set_mode((width, height))
    pygame.display.set_caption("Bresenham Circle Drawing")
    
    # Fill background with black
    screen.fill((0, 0, 0))

    # ----- Hardcoded circle values -----
    xc = 9   # X coordinate of circle center
    yc = 9   # Y coordinate of circle center
    r = 8    # Radius of the circle

    # Draw the circle
    draw_circle(screen, xc, yc, r, (255, 255, 255))
    
    # Update the display
    pygame.display.flip()

    # Keep the window open until closed by user
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

    # Quit Pygame
    pygame.quit()

# Run the program
if __name__ == "__main__":
    main()
