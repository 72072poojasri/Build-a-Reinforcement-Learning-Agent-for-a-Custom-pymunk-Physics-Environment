import argparse
import imageio
from stable_baselines3 import PPO
from environment import DoublePendulumEnv


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--model_path", type=str, required=True)
    parser.add_argument("--gif_path", type=str, default="media/output.gif")

    args = parser.parse_args()

    env = DoublePendulumEnv()
    model = PPO.load(args.model_path, env=env)

    obs, _ = env.reset()
    images = []

    for _ in range(200):
        action, _ = model.predict(obs, deterministic=True)
        obs, reward, done, truncated, _ = env.step(action)

        # Dummy frame (since no render yet)
        images.append((obs * 255).astype("uint8"))

        if done or truncated:
            obs, _ = env.reset()

    imageio.mimsave(args.gif_path, images, fps=10)
    print(f"GIF saved at {args.gif_path}")


if __name__ == "__main__":
    main()