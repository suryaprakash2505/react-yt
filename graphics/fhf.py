import sys
import pygame

def bresenham_line(x1, y1, x2, y2):
    """
    Generator that yields (x, y) points on the line from (x1,y1) to (x2,y2)
    using the general Bresenham algorithm (works for all octants).
    """
    x, y = x1, y1
    dx = abs(x2 - x1)
    sx = 1 if x1 < x2 else -1
    dy = -abs(y2 - y1)
    sy = 1 if y1 < y2 else -1
    err = dx + dy  

    while True:
        yield x, y
        if x == x2 and y == y2:
            break
        e2 = 2 * err
        if e2 >= dy:
            err += dy
            x += sx
        if e2 <= dx:
            err += dx
            y += sy

def main():
   
    try:
        x1 = int(input("Enter the x-coordinate of the first point: ").strip())
        y1 = int(input("Enter the y-coordinate of the first point: ").strip())
        x2 = int(input("Enter the x-coordinate of the second point: ").strip())
        y2 = int(input("Enter the y-coordinate of the second point: ").strip())
    except Exception as e:
        print("Invalid input (need integers). Exiting.")
        return

    
    PIXEL_SIZE = 6      
    MARGIN = 20         
    min_x = min(x1, x2)
    max_x = max(x1, x2)
    min_y = min(y1, y2)
    max_y = max(y1, y2)

    width = (max_x - min_x + 1) * PIXEL_SIZE + 2 * MARGIN
    height = (max_y - min_y + 1) * PIXEL_SIZE + 2 * MARGIN

    # Ensure minimum window size
    width = max(width, 200)
    height = max(height, 200)

    pygame.init()
    screen = pygame.display.set_mode((width, height))
    pygame.display.set_caption("Bresenham Line - Pixel Drawing")

    BG = (0, 0, 0)        
    PIXEL_COLOR = (255, 255, 255)  
    ORIGIN_COLOR = (0, 255, 0)     
    DEST_COLOR = (255, 0, 0)     

    clock = pygame.time.Clock()
    screen.fill(BG)


    def to_screen(px, py):
        sx = MARGIN + (px - min_x) * PIXEL_SIZE
        
        sy = MARGIN + (max_y - py) * PIXEL_SIZE
        return sx, sy

    
    for gx in range(min_x, max_x + 1):
        sx, _ = to_screen(gx, min_y)
        pygame.draw.line(screen, (20,20,20), (sx, 0), (sx, height))
    for gy in range(min_y, max_y + 1):
        _, sy = to_screen(min_x, gy)
        pygame.draw.line(screen, (20,20,20), (0, sy), (width, sy))

    
    for px, py in bresenham_line(x1, y1, x2, y2):
        sx, sy = to_screen(px, py)
        pygame.draw.rect(screen, PIXEL_COLOR, (sx, sy, PIXEL_SIZE, PIXEL_SIZE))

    
    sx1, sy1 = to_screen(x1, y1)
    sx2, sy2 = to_screen(x2, y2)
    pygame.draw.rect(screen, ORIGIN_COLOR, (sx1, sy1, PIXEL_SIZE, PIXEL_SIZE))
    pygame.draw.rect(screen, DEST_COLOR, (sx2, sy2, PIXEL_SIZE, PIXEL_SIZE))

    pygame.display.flip()

    
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                running = False
        clock.tick(30)

    pygame.quit()
    print("Exited.")

if __name__ == "__main__":
    main()
