import argparse
import os
from stable_baselines3 import PPO
from stable_baselines3.common.monitor import Monitor

from environment import DoublePendulumEnv


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--timesteps", type=int, default=10000)
    parser.add_argument("--reward_type", type=str, default="baseline")
    parser.add_argument("--save_path", type=str, default="models/ppo_model.zip")

    args = parser.parse_args()

    # Create folders if not exist
    os.makedirs("models", exist_ok=True)
    os.makedirs("logs", exist_ok=True)

    # Create environment
    env = DoublePendulumEnv(reward_type=args.reward_type)

    # Wrap with Monitor (for logging)
    env = Monitor(env, filename="logs/monitor.csv")

    # Create model
    model = PPO("MlpPolicy", env, verbose=1)

    # Train
    model.learn(total_timesteps=args.timesteps)

    # Save model
    model.save(args.save_path)

    print(f"Model saved at {args.save_path}")


if __name__ == "__main__":
    main()