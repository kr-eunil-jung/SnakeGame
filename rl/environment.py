import numpy as np
from game.snake import SnakeGame, Direction, Point, BLOCK_SIZE

class SnakeEnv:
    def __init__(self, width=640, height=480):
        self.game = SnakeGame(width, height)
        self.width = width
        self.height = height
        
        # Action space: [go straight, turn right, turn left]
        self.action_space = 3
        
        # Observation space: state vector
        self.observation_space = 11
        
        self.score = 0

    def reset(self):
        self.game.reset()
        self.score = 0
        self.current_step = 0
        return self._get_state()

    def step(self, action):
        self.current_step += 1
        
        # Check max steps limit
        if hasattr(self, 'max_steps') and self.max_steps > 0:
            if self.current_step >= self.max_steps:
                state = self._get_state()
                return state, -1.0, True, {}
        
        old_head = self.game.head.copy() if hasattr(self.game.head, 'copy') else Point(self.game.head.x, self.game.head.y)
        reward, done, score = self.game.play_step(action)
        
        # Calculate new state first
        state = self._get_state()
        
        # Reward shaping based on distance to food
        old_distance = abs(old_head.x - self.game.food.x) + abs(old_head.y - self.game.food.y)
        new_distance = abs(self.game.head.x - self.game.food.x) + abs(self.game.head.y - self.game.food.y)
        
        if done:
            reward = -10.0  # Die penalty
        elif score > self.score:  # Ate food
            reward = score * 0.5  # Reward proportional to current score
        else:
            reward = -0.1  # Penalty for each step to encourage faster completion
        
        self.score = score
        return state, reward, done, {}

    def _get_state(self):
        head = self.game.head
        point_l = Point(head.x - BLOCK_SIZE, head.y)
        point_r = Point(head.x + BLOCK_SIZE, head.y)
        point_u = Point(head.x, head.y - BLOCK_SIZE)
        point_d = Point(head.x, head.y + BLOCK_SIZE)

        dir_l = self.game.direction == Direction.LEFT
        dir_r = self.game.direction == Direction.RIGHT
        dir_u = self.game.direction == Direction.UP
        dir_d = self.game.direction == Direction.DOWN

        state = [
            # Danger straight
            (dir_r and self.game.is_collision(point_r)) or
            (dir_l and self.game.is_collision(point_l)) or
            (dir_u and self.game.is_collision(point_u)) or
            (dir_d and self.game.is_collision(point_d)),

            # Danger right
            (dir_u and self.game.is_collision(point_r)) or
            (dir_d and self.game.is_collision(point_l)) or
            (dir_l and self.game.is_collision(point_u)) or
            (dir_r and self.game.is_collision(point_d)),

            # Danger left
            (dir_d and self.game.is_collision(point_r)) or
            (dir_u and self.game.is_collision(point_l)) or
            (dir_r and self.game.is_collision(point_u)) or
            (dir_l and self.game.is_collision(point_d)),

            # Move direction
            dir_l,
            dir_r,
            dir_u,
            dir_d,

            # Food location
            self.game.food.x < head.x,  # food left
            self.game.food.x > head.x,  # food right
            self.game.food.y < head.y,  # food up
            self.game.food.y > head.y   # food down
        ]

        return np.array(state, dtype=int)

    def render(self):
        pass  # Renderer handles visualization
