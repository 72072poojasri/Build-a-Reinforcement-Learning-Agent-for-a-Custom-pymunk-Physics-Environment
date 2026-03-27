def step(self, action):
    force = action[0]

    # simple dynamics
    self.state[1] += force * 0.1
    self.state[0] += self.state[1]

    self.state[3] += force * 0.05
    self.state[2] += self.state[3]

    self.state[5] += force * 0.03
    self.state[4] += self.state[5]

    # ✅ ADD THIS LINE HERE
    if hasattr(self, "space"):
        self.space.step(1/60)

    theta1 = self.state[2]
    theta2 = self.state[4]

    reward = np.cos(theta1) + np.cos(theta2)

    if self.reward_type == "shaped":
        reward -= abs(self.state[0]) * 0.1
        reward -= abs(self.state[3]) * 0.01

    done = abs(self.state[0]) > 10 or abs(self.state[2]) > 3.14 or abs(self.state[4]) > 3.14

    return self.state, reward, done, False, {}