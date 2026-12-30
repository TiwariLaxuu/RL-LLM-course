"""Week 1: a random agent in FrozenLake.  pip install gymnasium"""
import gymnasium as gym

env = gym.make("FrozenLake-v1", is_slippery=False)
env.action_space.seed(0)

wins = 0
for episode in range(1000):
    state, _ = env.reset(seed=episode)
    done = False
    while not done:
        action = env.action_space.sample()  # no learning yet
        state, reward, terminated, truncated, _ = env.step(action)
        done = terminated or truncated
    wins += reward

print(f"Random agent reached the goal in {int(wins)} of 1000 episodes")
