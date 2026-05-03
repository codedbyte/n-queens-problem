import pygame
import random
import time

N = 8
TILE = 80
WIDTH = N * TILE
HEIGHT = N * TILE

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (220, 20, 60)
GREEN = (144, 238, 144)
DARK_GREEN = (34, 139, 34)

def count_conflicts(state):
    attacking = 0
    for i in range(len(state)):
        for j in range(i + 1, len(state)):
            if state[i] == state[j]:
                attacking += 1
            if abs(state[i] - state[j]) == abs(i - j):
                attacking += 1
    return attacking

def find_best_move(state):
    current_conflicts = count_conflicts(state)
    best = list(state)
    best_score = current_conflicts

    for col in range(N):
        for row in range(N):
            if state[col] == row:
                continue
            temp = list(state)
            temp[col] = row
            score = count_conflicts(temp)

            if score < best_score:
                best_score = score
                best = list(temp)

    return best, best_score

def draw_board(screen, state, is_solved=False):
    screen.fill(WHITE)

    for row in range(N):
        for col in range(N):
            if (row + col) % 2 == 0:
                color = GREEN if is_solved else WHITE
            else:
                color = DARK_GREEN if is_solved else BLACK

            pygame.draw.rect(screen, color, (col * TILE, row * TILE, TILE, TILE))

            if state[col] == row:
                center_x = col * TILE + TILE // 2
                center_y = row * TILE + TILE // 2
                pygame.draw.circle(screen, RED, (center_x, center_y), TILE // 3)

    pygame.display.flip()

def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption(f"{N}-Queens - Hill Climbing")
    clock = pygame.time.Clock()

    state = [random.randint(0, N - 1) for _ in range(N)]
    conflicts = count_conflicts(state)

    solved = False
    print("Running hill climbing...")

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        if not solved:
            draw_board(screen, state)
            time.sleep(0.2)

            if conflicts == 0:
                solved = True
                draw_board(screen, state, is_solved=True)
                print("Done! Solution found with no conflicts.")
            else:
                next_state, next_conflicts = find_best_move(state)

                if next_conflicts >= conflicts:
                    print("Stuck at local minimum, restarting...")
                    state = [random.randint(0, N - 1) for _ in range(N)]
                    conflicts = count_conflicts(state)
                else:
                    state = next_state
                    conflicts = next_conflicts
                    print(f"Improved - conflicts now: {conflicts}")

        clock.tick(5)

    pygame.quit()

if __name__ == "__main__":
    main()