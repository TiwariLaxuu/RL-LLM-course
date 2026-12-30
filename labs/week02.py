"""Week 2: tabular Q-learning on FrozenLake.  pip install gymnasium"""
import random
import gymnasium as gym

random.seed(0)
env = gym.make("FrozenLake-v1", is_slippery=False)
Q = [[0.0] * env.action_space.n for _ in range(env.observation_space.n)]
alpha, gamma, epsilon = 0.5, 0.95, 0.2


def greedy(state):
    best = max(Q[state])
    return random.choice([a for a, v in enumerate(Q[state]) if v == best])


for episode in range(2000):
    state, _ = env.reset()
    done = False
    while not done:
        action = random.randrange(4) if random.random() < epsilon else greedy(state)
        nxt, reward, terminated, truncated, _ = env.step(action)
        target = reward + (0 if terminated else gamma * max(Q[nxt]))
        Q[state][action] += alpha * (target - Q[state][action])
        state, done = nxt, terminated or truncated

wins = 0
for _ in range(100):
    state, _ = env.reset()
    done = False
    while not done:
        state, reward, terminated, truncated, _ = env.step(greedy(state))
        done = terminated or truncated
    wins += reward
print(f"Trained agent reached the goal in {int(wins)} of 100 episodes")
