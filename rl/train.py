from rl.environment import SnakeEnv
from rl.agent import DQNAgent
import numpy as np
import torch

def train(max_steps=500):
    env = SnakeEnv()
    
    # Set max steps per episode
    if hasattr(env, 'max_steps'):
        env.max_steps = max_steps
    
    agent = DQNAgent(state_size=11, action_size=3)
    
    total_episodes = 1000
    batch_size = 32
    update_target_interval = 100
    
    scores = []
    avg_scores = []
    
    for episode in range(total_episodes):
        state = env.reset()
        done = False
        total_reward = 0
        
        while not done:
            action = agent.act(state)
            next_state, reward, done, _ = env.step(action)
            agent.remember(state, action, reward, next_state, done)
            
            state = next_state
            total_reward += reward
            
            if len(agent.memory) > batch_size:
                agent.replay(batch_size)
        
        scores.append(total_reward)
        avg_score = np.mean(scores[-100:])
        avg_scores.append(avg_score)
        
        if episode % 10 == 0:
            print(f"Episode {episode}, Score: {total_reward}, Avg: {avg_score:.2f}, Epsilon: {agent.epsilon:.3f}")
        
        if episode % update_target_interval == 0:
            agent.update_target_model()
    
    # Save model
    agent.save('snake_dqn.pth')
    print("Training complete. Model saved to snake_dqn.pth")
    
    return scores, avg_scores

if __name__ == '__main__':
    train()
