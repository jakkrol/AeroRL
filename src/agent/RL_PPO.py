import gymnasium as gym

from stable_baselines3 import PPO
from stable_baselines3.common.env_util import make_vec_env

model = PPO("MlpPolicy", verbose=1)
model.learn(total_timesteps=1000)
model.save("ppo_test")