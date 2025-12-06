import copy
import math
import time

class MinimaxAI:
    def __init__(self, player, max_depth=4):
        self.player = player
        self.max_depth = max_depth
        self.node_count = 0
        
        self.position_weight = [
            [5,3,3,3,3,3,3,5],
            [3,1,1,1,1,1,1,3],
            [3,1,1,1,1,1,1,3],
            [3,1,1,1,1,1,1,3],
            [3,1,1,1,1,1,1,3],
            [3,1,1,1,1,1,1,3],
            [3,1,1,1,1,1,1,3],
            [5,3,3,3,3,3,3,5]
        ]

    def is_terminal_node(self, board, game_instance):
        return game_instance.is_game_over(board, self.player)

    def evaluate_board(self, board, game_instance):
        score = 0
        size = len(board)

        for r in range(size):
            for c in range(size):
                if board[r][c] == self.player:
                    score += self.position_weight[r][c]
                elif board[r][c] != ' ':
                    score -= self.position_weight[r][c]

        return score

    def get_best_move(self, board, game):
        self.node_count = 0
        start = time.time()

        best_value = -math.inf
        best_move = None
        
        moves = game.get_valid_moves(board, self.player)

        for move in moves:
            new_board = copy.deepcopy(board)
            game.make_move(move[0], move[1], new_board, self.player)

            value = self.minimax(
                new_board,
                self.max_depth - 1,
                -math.inf,
                math.inf,
                False,
                game
            )

            if value > best_value:
                best_value = value
                best_move = move

        end = time.time()

        print("\n==== ALPHA BETA REPORT ====")
        print("Total node      :", self.node_count)
        print("Waktu minimax   :", round(end - start, 6), "detik")
        print("Move terbaik    :", best_move)
        print("=========================\n")

        return best_move

    def minimax(self, board, depth, alpha, beta, maximizingPlayer, game_instance):
        self.node_count += 1

        if depth == 0 or self.is_terminal_node(board, game_instance):
            return self.evaluate_board(board, game_instance)

        current_player = self.player if maximizingPlayer else ('O' if self.player == 'X' else 'X')
        valid_moves = game_instance.get_valid_moves(board, current_player)

        if not valid_moves:
            return self.evaluate_board(board, game_instance)

        if maximizingPlayer:
            maxEval = -math.inf
            for move in valid_moves:
                new_board = copy.deepcopy(board)
                game_instance.make_move(move[0], move[1], new_board, current_player)

                eval_value = self.minimax(
                    new_board,
                    depth - 1,
                    alpha,
                    beta,
                    False,
                    game_instance
                )

                maxEval = max(maxEval, eval_value)
                alpha = max(alpha, maxEval)

                if beta <= alpha:
                    break

            return maxEval

        else:
            minEval = math.inf

            for move in valid_moves:
                new_board = copy.deepcopy(board)
                game_instance.make_move(move[0], move[1], new_board, current_player)

                eval_value = self.minimax(
                    new_board,
                    depth - 1,
                    alpha,
                    beta,
                    True,
                    game_instance
                )

                minEval = min(minEval, eval_value)
                beta = min(beta, minEval)

                if beta <= alpha:
                    break

            return minEval
