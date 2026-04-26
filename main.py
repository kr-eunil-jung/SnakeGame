import argparse
import torch
import numpy as np
import pygame
from game.renderer import SnakeGameRenderer
from rl.environment import SnakeEnv
from rl.agent import DQNAgent

def play_human():
    """Human play mode"""
    print("Starting Snake Game - Human Mode")
    print("Controls:")
    print("  Arrow Keys: Move snake (Up, Down, Left, Right)")
    print("  Q: Quit game")
    print("  After Game Over:")
    print("    R: Restart")
    print("    Q: Quit")
    print("")
    game = SnakeGameRenderer()
    game.manual_play()

def play_ai(model_path='snake_dqn.pth'):
    """AI play mode with trained model"""
    print(f"Loading AI model from {model_path}")
    
    pygame.init()
    
    # Create game directly without renderer's event processing
    from game.snake import SnakeGame, Direction, BLOCK_SIZE
    
    game = SnakeGame(640, 480)
    agent = DQNAgent(state_size=11, action_size=3)
    
    # Setup display for rendering
    display = pygame.display.set_mode((640, 480))
    pygame.display.set_caption('Snake Game - AI Mode')
    clock = pygame.time.Clock()
    font = pygame.font.SysFont('arial', 24)
    
    try:
        agent.load(model_path)
        print("Model loaded successfully")
    except FileNotFoundError:
        print(f"Error: Model file '{model_path}' not found")
        pygame.quit()
        return
    
    # Reset game to initial state
    game.reset()
    
    # Set epsilon to 0 for pure exploitation
    agent.epsilon = 0
    
    total_reward = 0
    done = False
    
    print("AI playing... Press Ctrl+C or close window to stop")
    
    try:
        while not done:
            # Process PyGame events to prevent "Not Responding"
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    done = True
            
            state = game.get_state()
            
            action = agent.act(state)
            # Convert DQN action (0=straight, 1=right, 2=left) to game action
            if action == 0:
                game_action = [1, 0, 0]
            elif action == 1:
                game_action = [0, 1, 0]
            else:
                game_action = [0, 0, 1]
            
            reward, done, score = game.play_step(game_action)
            total_reward += reward
            
            # Render
            display.fill((0, 0, 0))
            
            for pt in game.snake:
                pygame.draw.rect(
                    display,
                    (0, 128, 0),
                    pygame.Rect(pt.x, pt.y, BLOCK_SIZE, BLOCK_SIZE)
                )
            
            pygame.draw.rect(
                display,
                (255, 0, 0),
                pygame.Rect(game.food.x, game.food.y, BLOCK_SIZE, BLOCK_SIZE)
            )
            
            text = font.render(f"Score: {score}", True, (255, 255, 255))
            display.blit(text, [10, 10])
            
            if done:
                game_over_text = font.render("Game Over!", True, (255, 255, 0))
                quit_text = font.render("Press Q to Quit", True, (255, 255, 255))
                display.blit(game_over_text, [320 - game_over_text.get_width()//2, 240 - 20])
                display.blit(quit_text, [320 - quit_text.get_width()//2, 240 + 10])
            
            pygame.display.flip()
            clock.tick(15)
            
            if done:
                # Show game over screen for a moment then exit
                pygame.time.wait(2000)  # Wait 2 seconds
                break
                    
    except KeyboardInterrupt:
        print("\nStopped by user")
    
    pygame.quit()
    print(f"AI Game Over! Score: {score}, Total Reward: {total_reward}")

def train_agent(episodes=1000, max_steps=500):
    """Train the AI agent"""
    from rl.train import train
    scores, avg_scores = train(max_steps)
    
    # Print final results
    print("\nTraining completed!")
    print(f"Final average score (last 100 episodes): {np.mean(avg_scores[-100:]):.2f}")

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Snake Game - Human or AI')
    parser.add_argument('--mode', choices=['human', 'ai', 'train'], 
                       default='human', help='Game mode: human, ai, or train')
    parser.add_argument('--episodes', type=int, default=1000,
                       help='Number of training episodes')
    parser.add_argument('--max-steps', type=int, default=500,
                       help='Maximum steps per episode (0 = no limit)')
    
    args = parser.parse_args()
    
    if args.mode == 'human':
        play_human()
    elif args.mode == 'ai':
        play_ai()
    elif args.mode == 'train':
        train_agent(args.episodes, args.max_steps)
