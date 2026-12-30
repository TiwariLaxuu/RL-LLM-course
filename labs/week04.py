"""Week 4: project starter. A toy trading environment on simulated prices.

pip install gymnasium numpy
For learning only. Results here say nothing about real markets.
"""
import gymnasium as gym
import numpy as np


class ToyTrading(gym.Env):
    def __init__(self, length=200, cost=0.001):
        self.length, self.cost = length, cost
        self.action_space = gym.spaces.Discrete(2)  # 0 = cash, 1 = hold asset
        self.observation_space = gym.spaces.Box(-np.inf, np.inf, (5,), np.float32)

    def reset(self, seed=None, options=None):
        super().reset(seed=seed)
        self.returns = self.np_random.normal(0, 0.01, self.length + 5).astype(np.float32)
        self.t, self.position = 5, 0
        return self.returns[:5], {}

    def step(self, action):
        action = int(action)
        reward = action * float(self.returns[self.t]) - self.cost * abs(action - self.position)
        self.position, self.t = action, self.t + 1
        done = self.t >= len(self.returns)
        return self.returns[self.t - 5:self.t], reward, done, False, {}


if __name__ == "__main__":
    env = ToyTrading()
    for name, policy in [("always cash", lambda o: 0), ("always hold", lambda o: 1),
                         ("momentum", lambda o: int(o.sum() > 0))]:
        totals = []
        for seed in range(100):
            obs, _ = env.reset(seed=seed)
            done, total = False, 0.0
            while not done:
                obs, r, done, _, _ = env.step(policy(obs))
                total += r
            totals.append(total)
        print(f"{name:12s} mean total reward over 100 seeds: {np.mean(totals):+.4f}")
