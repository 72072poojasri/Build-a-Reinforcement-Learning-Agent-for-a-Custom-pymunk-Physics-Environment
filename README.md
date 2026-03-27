# Double Inverted Pendulum using Reinforcement Learning

## 📌 Project Overview

This project implements a custom **Double Inverted Pendulum** environment using `pymunk` and trains an agent using **Proximal Policy Optimization (PPO)** from `stable-baselines3`.

The goal is to balance two poles on a moving cart by applying continuous force.

---

## ⚙️ Environment Design

The environment is built using:

* `pymunk` for physics simulation
* `gymnasium` interface for RL compatibility

### Observation Space (6 values)

* Cart Position
* Cart Velocity
* Pole 1 Angle
* Pole 1 Angular Velocity
* Pole 2 Angle
* Pole 2 Angular Velocity

### Action Space

* Continuous force: `[-1, 1]`

---

## 🎯 Reward Function Design

### Baseline Reward

The baseline reward encourages upright poles:

```
reward = cos(theta1) + cos(theta2)
```

* Maximum reward when both poles are upright

---

### Shaped Reward

Additional penalties are introduced:

```
reward = cos(theta1) + cos(theta2)
         - 0.1 * |cart_position|
         - 0.01 * |angular_velocity|
```

#### Rationale:

* Encourages stability
* Prevents excessive movement
* Keeps cart near center

---

## 🚀 How to Run

### 1. Build Docker Image

```
docker-compose build
```

### 2. Train Model

```
docker-compose run train
```

### 3. Evaluate Model

```
docker-compose run evaluate
```

---

## 📊 Results

### Reward Comparison

The following plot compares baseline vs shaped reward learning:

![Reward Comparison](reward_comparison.png)

---

## 🎥 Agent Performance

### Initial Agent

![Initial](media/agent_initial.gif)

### Trained Agent

![Final](media/agent_final.gif)

---

## 📁 Project Structure

```
double-pendulum-rl/
│
├── environment.py
├── train.py
├── evaluate.py
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── README.md
│
├── logs/
├── models/
└── media/
```

---

## ✅ Conclusion

* Built a custom RL environment
* Implemented baseline and shaped rewards
* Trained PPO agent successfully
* Visualized results using plots and GIFs

---

## ⚠️ Notes

* Models and logs are not committed as per instructions
* All outputs are generated via scripts
