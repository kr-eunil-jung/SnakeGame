import pygame
from game.snake import SnakeGame, Direction, Point, BLOCK_SIZE

class SnakeGameRenderer:
    def __init__(self, width=640, height=480):
        # Initialize pygame if not already initialized
        if not pygame.get_init():
            pygame.init()
        
        self.game = SnakeGame(width, height)
        self.width = width
        self.height = height
        self.display = pygame.display.set_mode((self.width, self.height))
        pygame.display.set_caption('Snake Game')
        self.clock = pygame.time.Clock()
        # Font initialization - try specific font first, fallback to default
        try:
            self.font = pygame.font.SysFont('arial', 24)
        except pygame.error:
            # Fallback if specific font not available or display issue
            self.font = pygame.font.Font(None, 24)

    def play_step(self, action=None):
        # Process all events once at the start of the frame
        events = pygame.event.get()
        
        for event in events:
            if event.type == pygame.QUIT:
                return True, self.game.score
            
            if event.type == pygame.KEYDOWN:
                # Quit with Q key (anytime)
                if event.key == pygame.K_q:
                    return True, self.game.score
                
                # Restart with R key (only when game over)
                if event.key == pygame.K_r and hasattr(self, '_game_over_state') and self._game_over_state:
                    self.game.reset()
                    self._game_over_state = False
                    return False, 0
                
                # Movement keys (only when game is active)
                if not hasattr(self, '_game_over_state') or not self._game_over_state:
                    current_dir = self.game.direction
                    if event.key == pygame.K_LEFT:
                        if current_dir == Direction.UP:
                            action = [0, 0, 1]  # turn left from UP → LEFT
                        elif current_dir == Direction.DOWN:
                            action = [0, 1, 0]  # turn right from DOWN → LEFT
                        elif current_dir == Direction.LEFT:
                            action = [1, 0, 0]  # straight (already going LEFT)
                    elif event.key == pygame.K_RIGHT:
                        if current_dir == Direction.UP:
                            action = [0, 1, 0]  # turn right from UP → RIGHT
                        elif current_dir == Direction.DOWN:
                            action = [0, 0, 1]  # turn left from DOWN → RIGHT
                        elif current_dir == Direction.RIGHT:
                            action = [1, 0, 0]  # straight (already going RIGHT)
                    elif event.key == pygame.K_UP:
                        if current_dir == Direction.LEFT:
                            action = [0, 1, 0]  # turn right from LEFT → UP
                        elif current_dir == Direction.RIGHT:
                            action = [0, 0, 1]  # turn left from RIGHT → UP
                        elif current_dir == Direction.UP:
                            action = [1, 0, 0]  # straight (already going UP)
                    elif event.key == pygame.K_DOWN:
                        if current_dir == Direction.LEFT:
                            action = [0, 0, 1]  # turn left from LEFT → DOWN
                        elif current_dir == Direction.RIGHT:
                            action = [0, 1, 0]  # turn right from RIGHT → DOWN
                        elif current_dir == Direction.DOWN:
                            action = [1, 0, 0]  # straight (already going DOWN)

        if action is None:
            action = [1, 0, 0] 

        reward, game_over, score = self.game.play_step(action)
        
        # Track game over state
        if game_over:
            self._game_over_state = True
            # Display restart/quit instructions on screen
            self.display.fill((50, 50, 50))
            game_over_text = self.font.render(f"Game Over! Score: {score}", True, (255, 255, 0))
            restart_text = self.font.render("Press R to Restart", True, (255, 255, 255))
            quit_text = self.font.render("Press Q to Quit", True, (255, 255, 255))
            self.display.blit(game_over_text, [self.width//2 - game_over_text.get_width()//2, self.height//2 - 40])
            self.display.blit(restart_text, [self.width//2 - restart_text.get_width()//2, self.height//2 + 10])
            self.display.blit(quit_text, [self.width//2 - quit_text.get_width()//2, self.height//2 + 40])
            pygame.display.flip()
        else:
            self._game_over_state = False
            self._update_ui()
        
        self.clock.tick(15)  # Slightly slower game speed

        return game_over, score

    def _update_ui(self):
        self.display.fill((0, 0, 0))
        
        for pt in self.game.snake:
            pygame.draw.rect(
                self.display,
                (0, 128, 0),
                pygame.Rect(pt.x, pt.y, BLOCK_SIZE, BLOCK_SIZE)
            )
            pygame.draw.rect(
                self.display,
                (0, 96, 0),
                pygame.Rect(pt.x + 4, pt.y + 4, BLOCK_SIZE - 8, BLOCK_SIZE - 8)
            )

        pygame.draw.rect(
            self.display,
            (255, 0, 0),
            pygame.Rect(self.game.food.x, self.game.food.y, BLOCK_SIZE, BLOCK_SIZE)
        )

        text = self.font.render(f"Score: {self.game.score}", True, (255, 255, 255))
        self.display.blit(text, [10, 10])
        
        pygame.display.flip()

    def manual_play(self):
        print("Starting Snake Game - Human Mode")
        print("Use arrow keys to control the snake")
        print("Press Q anytime to quit")
        print("After game over, press R to restart or Q to quit")
        
        while True:
            self.game.reset()
            
            game_over = False
            score = 0
            
            while not game_over:
                # Call play_step - it will handle all events including arrow keys and Q key
                game_over, score = self.play_step(None)
            
            # Game over - wait for R or Q input
            while game_over:
                # Process events to check for input
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        print("Game closed.")
                        return score
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_q:
                            print("Game closed by user.")
                            return score
                        elif event.key == pygame.K_r:
                            game_over = False  # Restart
                            break
                
                # Keep updating display with game over screen
                self.clock.tick(10)  # Slower during game over

if __name__ == '__main__':
    pygame.init()
    game = SnakeGameRenderer()
    game.manual_play()
    pygame.quit()
