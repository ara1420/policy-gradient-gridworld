import os
import json
import statistics
import pygame
from grid_world import grid_world

LOG_DIR = os.path.join(os.path.dirname(__file__), 'logs')
SUCCESS_LOG = os.path.join(LOG_DIR, 'traces_success.jsonl')
FAILURE_LOG = os.path.join(LOG_DIR, 'traces_failure.jsonl')
VIS_DIR = os.path.join(LOG_DIR, 'visuals')


def load_jsonl(path):
    if not os.path.exists(path):
        return []
    out = []
    with open(path, 'r', encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                out.append(json.loads(line))
            except Exception:
                continue
    return out


def summarize(successes, failures):
    total = len(successes) + len(failures)
    succ = len(successes)
    rate = succ / total if total > 0 else 0.0
    steps_succ = [e['steps'] for e in successes] if successes else []
    rewards_succ = [e['reward'] for e in successes] if successes else []
    summary = {
        'total_episodes': total,
        'success_count': succ,
        'success_rate': rate,
        'success_mean_steps': statistics.mean(steps_succ) if steps_succ else None,
        'success_median_steps': statistics.median(steps_succ) if steps_succ else None,
        'success_mean_reward': statistics.mean(rewards_succ) if rewards_succ else None,
    }
    return summary


def render_trajectory(env, trajectory, filename, cell=24):
    pygame.init()
    xlen = env.xlen
    ylen = env.ylen
    w = xlen * cell
    h = ylen * cell
    surf = pygame.Surface((w, h))

    # draw map
    map_data = env.get_map_data()
    for y in range(ylen):
        for x in range(xlen):
            i = x + y * xlen
            tile = map_data[i]
            rect = pygame.Rect(x * cell, y * cell, cell, cell)
            color = (200, 200, 200) if tile == 1 else (255, 255, 255)
            pygame.draw.rect(surf, color, rect)
            pygame.draw.rect(surf, (180,180,180), rect, 1)

    # draw trajectory lines
    if trajectory:
        points = [(p[0] * cell + cell // 2, p[1] * cell + cell // 2) for p in trajectory]
        pygame.draw.lines(surf, (255, 0, 0), False, points, 3)
        # start
        pygame.draw.circle(surf, (0, 200, 0), points[0], max(3, cell//4))
        # end
        pygame.draw.circle(surf, (0, 0, 200), points[-1], max(3, cell//4))

    # draw goal
    g = env.reward_pos
    gp = (g[0] * cell + cell // 2, g[1] * cell + cell // 2)
    pygame.draw.circle(surf, (255, 215, 0), gp, max(4, cell//3))

    pygame.image.save(surf, filename)


def main(sample_success=10, sample_failure=3):
    os.makedirs(VIS_DIR, exist_ok=True)
    successes = load_jsonl(SUCCESS_LOG)
    failures = load_jsonl(FAILURE_LOG)

    summary = summarize(successes, failures)
    print('Summary:')
    for k, v in summary.items():
        print(f'  {k}: {v}')

    # save summary
    with open(os.path.join(LOG_DIR, 'summary.json'), 'w', encoding='utf-8') as f:
        json.dump(summary, f, ensure_ascii=False, indent=2)

    env = grid_world()

    # sample and render successes
    for i, e in enumerate(successes[:sample_success]):
        fn = os.path.join(VIS_DIR, f'success_{i+1:03d}.png')
        render_trajectory(env, e.get('trajectory', []), fn)

    # sample and render failures
    for i, e in enumerate(failures[:sample_failure]):
        fn = os.path.join(VIS_DIR, f'failure_{i+1:03d}.png')
        render_trajectory(env, e.get('trajectory', []), fn)

    print(f'Wrote {len(successes[:sample_success])} success images and {len(failures[:sample_failure])} failure images to {VIS_DIR}')


if __name__ == '__main__':
    main()
