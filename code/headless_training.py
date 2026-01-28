import os
import json
import numpy as np
from grid_world import grid_world
from policy_gradient import network


def run_headless(episodes=200, max_steps=200, log_first_n=3):
    env = grid_world()
    xlen = env.xlen
    ylen = env.ylen
    pg = network(xlen * ylen, 200, 4)

    # epsilon decay schedule
    pg.epsilon = 0.6
    min_eps = 0.01
    eps_decay = (pg.epsilon - min_eps) / episodes

    reward_sum = 0.0
    running_reward = None
    episode_number = 0

    print("Headless training start")
    print(f"episodes={episodes}, max_steps={max_steps}, batch_size={pg.batch_size}")

    # prepare logs
    log_dir = os.path.join(os.path.dirname(__file__), 'logs')
    os.makedirs(log_dir, exist_ok=True)
    success_file = os.path.join(log_dir, 'traces_success.jsonl')
    failure_file = os.path.join(log_dir, 'traces_failure.jsonl')

    for ep in range(1, episodes + 1):
        observation = env.reset()
        pg.reset()
        ep_reward = 0.0
        steps = 0
        detailed = []
        trajectory = []

        for t in range(max_steps):
            x = np.zeros(shape=(xlen * ylen), dtype=np.float32)
            x[observation[1] * xlen + observation[0]] = 1
            x[env.reward_pos[1] * xlen + env.reward_pos[0]] = 1

            aprob = pg.forward(x)
            action = pg.select_action(aprob)
            observation, reward, done = env.step(action)
            # record reward (shaping applied in env)
            pg.record_reward(reward)
            ep_reward += reward
            steps += 1
            trajectory.append([int(observation[0]), int(observation[1])])

            if ep <= log_first_n:
                detailed.append((steps, observation.copy(), reward))

            if done:
                break

        # end episode
        if len(pg.drs) > 0:
            pg.backward()
        if ep % pg.batch_size == 0:
            pg.update()

        # epsilon decay
        pg.epsilon = max(min_eps, pg.epsilon - eps_decay)

        running_reward = ep_reward if running_reward is None else running_reward * 0.99 + ep_reward * 0.01

        if ep % 1 == 0:
            print(f"ep {ep}: reward={ep_reward:.3f}, running_mean={running_reward:.3f}, steps={steps}, epsilon={pg.epsilon:.3f}")

        if ep <= log_first_n:
            print("  Detailed trace (step, pos(x,y), reward):")
            for s, pos, r in detailed:
                print(f"    {s}: ({pos[0]},{pos[1]}) r={r:.3f}")

        # save trajectory to success/failure log
        success = (trajectory and trajectory[-1] == [env.reward_pos[0], env.reward_pos[1]])
        out = {'ep': ep, 'success': bool(success), 'steps': steps, 'reward': float(ep_reward), 'trajectory': trajectory}
        with open(success_file if success else failure_file, 'a', encoding='utf-8') as f:
            f.write(json.dumps(out, ensure_ascii=False) + "\n")

    print("Headless training finished")


if __name__ == '__main__':
    run_headless(episodes=120, max_steps=200, log_first_n=3)
