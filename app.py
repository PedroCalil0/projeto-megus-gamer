import pygame
import random
import sys

def main():
    pygame.init()
    info = pygame.display.Info()
    screen = pygame.display.set_mode((info.current_w, info.current_h), pygame.FULLSCREEN)
    pygame.display.set_caption("Azul (D) / Vermelho (E)")
    pygame.mouse.set_visible(False)
    clock = pygame.time.Clock()

    RED = (255, 0, 0)
    BLUE = (0, 0, 255)
    BLACK = (0, 0, 0)

    def draw(color):
        screen.fill(color)
        pygame.display.flip()

    def other_color(color):
        return BLUE if color == RED else RED

    current_color = random.choice([RED, BLUE])
    draw(current_color)

    state = "stimulus"  # ou "black"
    black_start = 0

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False

                if state == "stimulus":
                    # Exige a tecla correta:
                    if (current_color == BLUE and event.key == pygame.K_d) or \
                       (current_color == RED  and event.key == pygame.K_a):
                        draw(BLACK)
                        black_start = pygame.time.get_ticks()
                        state = "black"

        if state == "black":
            if pygame.time.get_ticks() - black_start >= 3000:
                # 50% fica igual, 50% troca
                if random.random() < 0.5:
                    next_color = current_color
                else:
                    next_color = other_color(current_color)
                current_color = next_color
                draw(current_color)
                state = "stimulus"

        clock.tick(60)

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()