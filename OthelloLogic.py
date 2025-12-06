import pygame

import Minimax as minimax
import AlphaBetaPrunning as alpha

class OthelloGUI:
    def __init__(self, board_size=4, ai_player=None, max_depth=4):
        if board_size < 4 or board_size % 2 != 0:
            raise ValueError("Ukuran board harus genap dan minimal 4")
        
        self.board_size = board_size
        self.paused = False

        self.board = []
        for _ in range(board_size):
            row = []
            for _ in range(board_size):
                row.append(' ')
            self.board.append(row)

        
        mid = board_size // 2
        self.board[mid-1][mid-1] = 'O'
        self.board[mid-1][mid] = 'X'
        self.board[mid][mid-1] = 'X'
        self.board[mid][mid] = 'O'
        
        self.current_player = 'X'
        self.ai_player = ai_player
        
        if ai_player:
            # self.ai = minimax.MinimaxAI(ai_player, max_depth)
            self.ai = alpha.MinimaxAI(ai_player, max_depth)
        else:
            self.ai = None
        
        pygame.init()
        self.cell_size = 80
        self.board_margin = 50
        self.info_height = 150
        self.window_size = self.board_size * self.cell_size + 2 * self.board_margin
        self.screen = pygame.display.set_mode((self.window_size, self.window_size + self.info_height))
        pygame.display.set_caption(f'Othello {board_size}x{board_size}')
        
        self.BG_COLOR = (34, 139, 34)  # Green
        self.LINE_COLOR = (0, 0, 0)
        self.BLACK = (0, 0, 0)
        self.WHITE = (255, 255, 255)
        self.GRAY = (128, 128, 128)
        self.HIGHLIGHT = (255, 255, 0, 100)
        self.INFO_BG = (240, 240, 240)
        
        self.font_large = pygame.font.Font(None, 36)
        self.font_medium = pygame.font.Font(None, 28)
        self.font_small = pygame.font.Font(None, 24)
        
        self.game_over = False
        self.winner = None
        self.ai_thinking = False
    def draw_pause_menu(self):
        overlay = pygame.Surface((self.window_size, self.window_size + self.info_height))
        overlay.set_alpha(200)
        overlay.fill((0, 0, 0))
        self.screen.blit(overlay, (0, 0))

        title = self.font_large.render("PAUSED", True, (255, 255, 255))
        title_rect = title.get_rect(center=(self.window_size // 2, 150))
        self.screen.blit(title, title_rect)

        buttons = [("Lanjutkan", 0), ("Restart", 1), ("Kembali ke Menu", 2)]
        self.pause_buttons = []

        start_y = 250
        for text, idx in buttons:
            btn_surface = self.font_medium.render(text, True, (255, 255, 255))
            btn_rect = btn_surface.get_rect(center=(self.window_size // 2, start_y + idx * 70))
            pygame.draw.rect(self.screen, (60, 60, 60), btn_rect.inflate(40, 20), border_radius=10)
            self.screen.blit(btn_surface, btn_rect)
            self.pause_buttons.append(btn_rect.inflate(40, 20))

        
    def is_valid_move(self, row, col, board=None, player=None):
        if board is None:
            board = self.board
        if player is None:
            player = self.current_player
        if row < 0 or row >= self.board_size or col < 0 or col >= self.board_size:
            return False
        if board[row][col] != ' ':
            return False
        directions = [(-1,-1), (-1,0), (-1,1), (0,-1), (0,1), (1,-1), (1,0), (1,1)]
        opponent = 'O' if player == 'X' else 'X'
        for dr, dc in directions:
            r, c = row + dr, col + dc
            found_opponent = False
            while 0 <= r < self.board_size and 0 <= c < self.board_size:
                if board[r][c] == opponent:
                    found_opponent = True
                elif board[r][c] == player and found_opponent:
                    return True
                else:
                    break
                r += dr
                c += dc
        return False
    
    def get_valid_moves(self, board=None, player=None):
        if board is None:
            board = self.board
        if player is None:
            player = self.current_player
        moves = []
        for i in range(self.board_size):
            for j in range(self.board_size):
                if self.is_valid_move(i, j, board, player):
                    moves.append((i, j))
        return moves
    
    def make_move(self, row, col, board=None, player=None):
        if board is None:
            board = self.board
        if player is None:
            player = self.current_player
        if not self.is_valid_move(row, col, board, player):
            return False
        board[row][col] = player
        directions = [(-1,-1), (-1,0), (-1,1), (0,-1), (0,1), (1,-1), (1,0), (1,1)]
        opponent = 'O' if player == 'X' else 'X'
        for dr, dc in directions:
            r, c = row + dr, col + dc
            to_flip = []
            while 0 <= r < self.board_size and 0 <= c < self.board_size:
                if board[r][c] == opponent:
                    to_flip.append((r, c))
                elif board[r][c] == player and to_flip:
                    for fr, fc in to_flip:
                        board[fr][fc] = player
                    break
                else:
                    break
                r += dr
                c += dc
        return True
    
    def count_pieces(self, board=None):
        if board is None:
            board = self.board
        x_count = sum(row.count('X') for row in board)
        o_count = sum(row.count('O') for row in board)
        return x_count, o_count
    
    def is_game_over(self, board=None, player=None):
        if board is None:
            board = self.board
        if player is None:
            player = self.current_player
        empty_exists = False
        for row in board:
            for cell in row:
                if cell == ' ':
                    empty_exists = True
                    break
            if empty_exists:
                break

        if empty_exists:
            player_has_moves = False
            valid_moves_player = self.get_valid_moves(board, player)
            if valid_moves_player:
                player_has_moves = True

            if player_has_moves:
                return False

            opponent = 'O' if player == 'X' else 'X'

            opponent_has_moves = False
            valid_moves_opponent = self.get_valid_moves(board, opponent)
            if valid_moves_opponent:
                opponent_has_moves = True

            if opponent_has_moves:
                return False

            return True

        return True
    
    def draw_board(self):
        self.screen.fill(self.BG_COLOR)
        
        for i in range(self.board_size + 1):
            pygame.draw.line(self.screen, self.LINE_COLOR,
                           (self.board_margin, self.board_margin + i * self.cell_size),
                           (self.board_margin + self.board_size * self.cell_size, 
                            self.board_margin + i * self.cell_size), 2)
            pygame.draw.line(self.screen, self.LINE_COLOR,
                           (self.board_margin + i * self.cell_size, self.board_margin),
                           (self.board_margin + i * self.cell_size, 
                            self.board_margin + self.board_size * self.cell_size), 2)
        
        for row in range(self.board_size):
            for col in range(self.board_size):
                if self.board[row][col] != ' ':
                    center_x = self.board_margin + col * self.cell_size + self.cell_size // 2
                    center_y = self.board_margin + row * self.cell_size + self.cell_size // 2
                    radius = self.cell_size // 2 - 5
                    
                    if self.board[row][col] == 'X':
                        pygame.draw.circle(self.screen, self.BLACK, (center_x, center_y), radius)
                    else:
                        pygame.draw.circle(self.screen, self.WHITE, (center_x, center_y), radius)
        
        if not self.game_over and not self.ai_thinking:
            valid_moves = self.get_valid_moves()
            for row, col in valid_moves:
                center_x = self.board_margin + col * self.cell_size + self.cell_size // 2
                center_y = self.board_margin + row * self.cell_size + self.cell_size // 2
                pygame.draw.circle(self.screen, self.GRAY, (center_x, center_y), 8)
    
    def draw_info(self):
        info_y = self.board_margin + self.board_size * self.cell_size
        pygame.draw.rect(self.screen, self.INFO_BG, 
                        (0, info_y, self.window_size, self.info_height))
        
        x_count, o_count = self.count_pieces()
        
        score_text = f"X (Hitam): {x_count}  |  O (Putih): {o_count}"
        score_surface = self.font_medium.render(score_text, True, self.BLACK)
        score_rect = score_surface.get_rect(center=(self.window_size // 2, info_y + 30))
        self.screen.blit(score_surface, score_rect)
        
        if self.game_over:
            if self.winner == 'X':
                status = "Pemain X (Hitam) MENANG!"
            elif self.winner == 'O':
                status = "Pemain O (Putih) MENANG!"
            else:
                status = "SERI!"
            color = (0, 128, 0)
        elif self.ai_thinking:
            status = "AI sedang berpikir..."
            color = (255, 0, 0)
        else:
            if self.current_player == 'X':
                player_name = "Hitam (X)"
            else:
                player_name = "Putih (O)"
            status = f"Giliran: {player_name}"
            color = self.BLACK
        
        status_surface = self.font_large.render(status, True, color)
        status_rect = status_surface.get_rect(center=(self.window_size // 2, info_y + 70))
        self.screen.blit(status_surface, status_rect)
        
        if not self.game_over:
            inst_text = "Klik pada posisi yang ditandai untuk bermain"
            inst_surface = self.font_small.render(inst_text, True, self.GRAY)
            inst_rect = inst_surface.get_rect(center=(self.window_size // 2, info_y + 110))
            self.screen.blit(inst_surface, inst_rect)
    
    def get_cell_from_mouse(self, pos):
        x, y = pos
        if (self.board_margin <= x <= self.board_margin + self.board_size * self.cell_size and
            self.board_margin <= y <= self.board_margin + self.board_size * self.cell_size):
            col = (x - self.board_margin) // self.cell_size
            row = (y - self.board_margin) // self.cell_size
            return row, col
        return None
    
    def check_game_over(self):
        if self.is_game_over():
            self.game_over = True
            x_count, o_count = self.count_pieces()
            if x_count > o_count:
                self.winner = 'X'
            elif o_count > x_count:
                self.winner = 'O'
            else:
                self.winner = None
            return True
        return False
    
    def play(self):
        clock = pygame.time.Clock()
        running = True
        
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_p:
                        self.paused = not self.paused

                
                if event.type == pygame.MOUSEBUTTONDOWN and not self.game_over:
                    if self.paused:
                        mx, my = event.pos
                        for i, rect in enumerate(self.pause_buttons):
                            if rect.collidepoint(mx, my):
                                if i == 0: 
                                    self.paused = False

                                elif i == 1: 
                                    self.__init__(self.board_size, self.ai_player, self.ai.max_depth)

                                elif i == 2:
                                    return  "MENU"

                        continue

                    if not self.ai_thinking and (not self.ai or self.current_player != self.ai_player):
                        cell = self.get_cell_from_mouse(event.pos)
                        if cell:
                            row, col = cell
                            valid_moves = self.get_valid_moves()
                            if (row, col) in valid_moves:
                                self.make_move(row, col)
                                if self.current_player == 'X':
                                    self.current_player = 'O'
                                else:
                                    self.current_player = 'X'

                                self.draw_board()
                                self.draw_info()
                                pygame.display.flip()
                                pygame.time.delay(2000)
                                if not self.check_game_over():
                                    if not self.get_valid_moves():
                                        if self.current_player == 'X':
                                            self.current_player = 'O'
                                        else:
                                            self.current_player = 'X'

                                        self.check_game_over()
            
            if not self.game_over and self.ai and self.current_player == self.ai_player and not self.ai_thinking:
                self.ai_thinking = True
                pygame.display.flip()
                
                move = self.ai.get_best_move(self.board, self)
                self.make_move(move[0], move[1])
                if self.current_player == 'X':
                    self.current_player = 'O'
                else:
                    self.current_player = 'X'

                self.ai_thinking = False
                
                if not self.check_game_over():
                    if not self.get_valid_moves():
                        if self.current_player == 'X':
                            self.current_player = 'O'
                        else:
                            self.current_player = 'X'

                        self.check_game_over()
            if self.paused:
                self.draw_board()
                self.draw_info()
                self.draw_pause_menu()
                pygame.display.flip()
                clock.tick(30)
                continue

            self.draw_board()
            self.draw_info()
            pygame.display.flip()
            clock.tick(30)
        
        pygame.quit()
        return