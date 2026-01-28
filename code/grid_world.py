# -*- coding: utf-8 -*-
import pygame
from pathlib import Path

class grid_world:
    def __init__(self):
        self.grid_size = 32
        self.xlen = 15
        self.ylen = 15

        self.agent_pos = [1, 1]
        self.reward_pos = [2, 12]
        self.cycle = 2
        self.episode_counter = 0

        pygame.init()
        self.screen = pygame.display.set_mode(
            (self.grid_size * self.xlen, self.grid_size * self.ylen)
        )
        self.clock = pygame.time.Clock()

        # 画像
        root = Path(__file__).resolve().parent.parent
        img = root / "images"
        self.img_agent = pygame.transform.scale(
            pygame.image.load(img / "agent.png"),
            (self.grid_size, self.grid_size)
        )
        self.img_reward = pygame.transform.scale(
            pygame.image.load(img / "cheese.png"),
            (self.grid_size, self.grid_size)
        )
        self.img_bg = pygame.image.load(img / "chip.png")

        self.map_data = self.get_map_data()

    def get_map_data(self):
        return [
            1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,
            1,0,0,0,1,1,1,1,1,1,0,0,0,1,1,
            1,0,0,0,1,1,1,1,1,1,0,0,0,1,1,
            1,0,0,0,1,1,1,1,1,1,0,0,0,1,1,
            1,1,1,0,0,0,1,1,1,0,0,0,1,1,1,
            1,1,1,1,0,0,0,1,0,0,0,1,1,1,1,
            1,1,1,1,1,0,0,0,0,0,1,1,1,1,1,
            1,1,1,1,1,1,0,0,0,1,1,1,1,1,1,
            1,1,1,1,1,0,0,0,0,0,1,1,1,1,1,
            1,1,1,1,0,0,0,1,0,0,0,1,1,1,1,
            1,1,1,0,0,0,1,1,1,0,0,0,1,1,1,
            1,0,0,0,1,1,1,1,1,1,0,0,0,1,1,
            1,0,0,0,1,1,1,1,1,1,0,0,0,1,1,
            1,0,0,0,1,1,1,1,1,1,0,0,0,1,1,
            1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,
        ]

    def render(self):
        for y in range(self.ylen):
            for x in range(self.xlen):
                i = x + y * self.xlen
                c = self.map_data[i]
                self.screen.blit(
                    self.img_bg,
                    (x*self.grid_size, y*self.grid_size),
                    (32*c, 0, 32, 32)
                )

        self.screen.blit(
            self.img_agent,
            (self.agent_pos[0]*self.grid_size, self.agent_pos[1]*self.grid_size)
        )
        self.screen.blit(
            self.img_reward,
            (self.reward_pos[0]*self.grid_size, self.reward_pos[1]*self.grid_size)
        )

        pygame.display.update()
        self.clock.tick(60)

    def check(self, action):
        new_pos = [
            self.agent_pos[0] + action[0],
            self.agent_pos[1] + action[1]
        ]
        idx = new_pos[0] + new_pos[1]*self.xlen
        if self.map_data[idx] == 1:
            return self.agent_pos
        return new_pos

    def step(self, action):
        actions = [[0,1],[0,-1],[1,0],[-1,0],[0,0]]
        reward = 0
        done = False

        self.episode_counter += 1
        self.agent_pos = self.check(actions[action])

        if self.agent_pos == self.reward_pos:
            reward = 1
            self.cycle = (self.cycle + 1) % 4

        if self.episode_counter % 1000 == 0:
            done = True

        return self.agent_pos, reward, done

    def reset(self):
        self.agent_pos = [1,1]
        self.reward_pos = [2,12]
        self.episode_counter = 0
        return self.agent_pos
