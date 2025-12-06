import pygame
import sys

from OthelloLogic import OthelloGUI

def get_game_window_size():
    temp_game = OthelloGUI(board_size=8, ai_player='O', max_depth=2)
    return temp_game.window_size, temp_game.window_size + temp_game.info_height

def textWriter(screen, text, font, color, x, y, center=True):
    surface = font.render(text, True, color)
    rect = surface.get_rect()
    if center:
        rect.center = (x, y)
    else:
        rect.topleft = (x, y)
    screen.blit(surface, rect)

def main_menu(screen, window_size):
    fontJudul = pygame.font.Font(None, 80)
    fontMenu = pygame.font.Font(None, 50)

    h = screen.get_height()

    pilihanMenu = [
        ("PLAY", window_size // 2, h // 2 - 60),
        ("HOW TO PLAY", window_size // 2, h // 2),
        ("EXIT", window_size // 2, h // 2 + 60)
    ]


    while True:
        screen.fill((30, 30, 30))
        posisiMouse = pygame.mouse.get_pos()

        textWriter(screen, "OTHELLO", fontJudul, (255, 255, 255), window_size // 2, 150)

        for text, x, y in pilihanMenu:
            color = (255, 255, 0) if pygame.Rect(x - 100, y - 30, 200, 60).collidepoint(posisiMouse) else (200, 200, 200)
            textWriter(screen, text, fontMenu, color, x, y)

        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.MOUSEBUTTONDOWN:
                mx, my = event.pos

                if pygame.Rect(pilihanMenu[0][1] - 100, pilihanMenu[0][2] - 30, 200, 60).collidepoint(mx, my):
                    return "PLAY"

                if pygame.Rect(pilihanMenu[1][1] - 100, pilihanMenu[1][2] - 30, 200, 60).collidepoint(mx, my):
                    how_to_play(screen, window_size)

                if pygame.Rect(pilihanMenu[2][1] - 100, pilihanMenu[2][2] - 30, 200, 60).collidepoint(mx, my):
                    pygame.quit()
                    sys.exit()

def pilihanKesulitan(screen, window_size):
    font = pygame.font.Font(None, 50)

    difficulties = [
        ("EASY (Depth 2)", 2),
        ("MEDIUM (Depth 4)", 4),
        ("HARD (Depth 6)", 6),
        ("EXPERT (Depth 8)", 8)
    ]

    positions = []
    print(positions)
    base_y = 250
    for i, (label, depth) in enumerate(difficulties):
        positions.append((label, depth, window_size // 2, base_y + i * 70))

    while True:
        screen.fill((20, 20, 20))
        posisiMouse = pygame.mouse.get_pos()

        textWriter(screen, "Select AI Difficulty", font, (255, 255, 255), window_size // 2, 150)

        for label, depth, x, y in positions:
            rect = pygame.Rect(x - 200, y - 30, 400, 60)
            color = (255, 255, 0) if rect.collidepoint(posisiMouse) else (200, 200, 200)
            textWriter(screen, label, font, color, x, y)

        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.MOUSEBUTTONDOWN:
                mx, my = event.pos
                for label, depth, x, y in positions:
                    rect = pygame.Rect(x - 200, y - 30, 400, 60)
                    if rect.collidepoint(mx, my):
                        return depth
                    
def how_to_play(screen, window_size):
    fontTitle = pygame.font.Font(None, 60)
    fontText = pygame.font.Font(None, 32)
    fontSmall = pygame.font.Font(None, 28)

    instructions = [
        "Othello adalah permainan strategi antara 2 pemain:",
        "- Hitam (Player) dan Putih (AI).",
        "",
        "Cara bermain:",
        "1. Pemain menempatkan bidak di papan.",
        "2. Bidak baru harus mengapit bidak lawan secara",
        "   horizontal, vertikal, atau diagonal.",
        "3. Semua bidak lawan yang terjepit akan berubah",
        "   menjadi warna pemain.",
        "",
        "Tujuan permainan:",
        "- Memiliki bidak terbanyak ketika papan penuh",
        "  atau tidak ada langkah tersisa.",
        "",
        "Klik di mana saja untuk kembali."
    ]

    running = True
    while running:
        screen.fill((25, 25, 25))
        textWriter(screen, "HOW TO PLAY", fontTitle, (255, 255, 255), window_size // 2, 80)

        y_offset = 150
        for line in instructions:
            textWriter(screen, line, fontText, (230, 230, 230), window_size // 2, y_offset)
            y_offset += 35

        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.MOUSEBUTTONDOWN:
                return

if __name__ == "__main__":
    pygame.init()
    game_w, game_h = get_game_window_size()
    screen = pygame.display.set_mode((game_w, game_h))
    pygame.display.set_caption("Othello Main Menu")

    choice = main_menu(screen, game_w) 

    if choice == "PLAY":
        depth = pilihanKesulitan(screen, game_w)
        game = OthelloGUI(board_size=8, ai_player='O', max_depth=depth)

        while True:
            result = game.play()

            if result == "MENU":
                choice = main_menu(screen, game_w)

                if choice == "PLAY":
                    depth = pilihanKesulitan(screen, game_w)
                    game = OthelloGUI(board_size=8, ai_player='O', max_depth=depth)
                    continue
                else:
                    pygame.quit()
                    sys.exit()

            break

