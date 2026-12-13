import math
import gymnasium as gym
env = gym.make("CartPole-v1",render_mode="human")

observation, info = env.reset(seed=42)
env.action_space.seed(42)
count = 0
kill = 0
eps = 10
episode_steps = {}  # run number -> (timesteps, reason it ended)
for _ in range(1000):
    if observation[2] > 0 and observation[3] > 0 :
        action = 1
    elif observation[2] < 0 and observation[3] < 0:
        action = 0
    elif observation[2] > 0 and observation[3] < 0:
        action = 0
    else:
        action = 1
    print("Action taken: {}".format(action))
    observation, reward, terminated, truncated, info = env.step(action)
    count +=1
    if terminated or truncated:
        print("Observation at fail episode: {}".format(observation))
        kill += 1
        cart_pos = observation[0]
        pole_angle = observation[2]  # radians
        reasons = []
        if abs(cart_pos) > 2.4:
            reasons.append("cart position past +/-2.4")
        if abs(pole_angle) > math.radians(12):
            reasons.append("pole angle past +/-12 deg")
        if truncated:
            reasons.append("time limit (500 steps)")
        reason = " and ".join(reasons)
        episode_steps[kill] = (count, reason)
        print("Episode finished after {} timesteps".format(count))

        print("terminated: {}, truncated: {}".format(terminated, truncated))
        count = 0
        observation, info = env.reset()
        print("Observation at start of new episode: {}".format(observation))
        if kill == eps: 
            env.close()
            break
        

env.close()
total = 0
print("Timesteps per run:")
for run, (steps, reason) in episode_steps.items():
    print("  run {}: {} timesteps, {}".format(run, steps, reason))
    total+= steps
print("AVG TIMESTEP: ",total/eps)
