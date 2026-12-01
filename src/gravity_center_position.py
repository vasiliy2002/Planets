from scipy import optimize
from kepler_pos import KeplerPosition
from consts import *

import configs.config as config
import numpy as np
import time
import math

def gravity_sum(r, poses, masses, bbox):
    if not isinstance(r, np.ndarray):
        return np.array([0, 0])
    delta_pos = poses - r
    k  = masses * 10 ** 25 / ((delta_pos ** 2).sum(axis=-1) ** 1.5 + 1e-7)
    res_vec = delta_pos * k[:, None]

    penalty = 0
    if r[0] < bbox[0] or r[0] > bbox[2] or r[1] < bbox[1] or r[1] > bbox[3]:
        return np.array([1E+40, 1E+40])
    return (res_vec.sum(axis=0)).astype(float)

class GravityCenterPosition():
    def __init__(self, planets, origin, max_diff=1E5):
        self.planets = planets
        self.max_diff = max_diff
        self.pos = [[0] * len(self.planets), [0] * len(self.planets)]
        self.origin = origin
        self.line = list()
        self.orbit_changed = False

    def get_origin_coords(self):
        res = [[], []]
        ox, oy = self.origin.get_xy()
        for i in range(len(self.pos[0])):
            res[0].append(self.pos[0][i] - ox)
            res[1].append(self.pos[1][i] - oy)
        return res

    def check_pos(self, r, bbox):
        if not isinstance(r, np.ndarray):
            return np.array([0, 0])
        x, y = r
        force = np.zeros(2)
        p = np.array([x, y])
        print("---------")
        for i, planet in enumerate(self.planets):
            r = planet.get_origin_coords()
            r = np.array(r)
            r = r - p
            print(i, 10**25 * MASSES[i] * r / (r.dot(r) ** 1.5 + 1e-7))
            force += 10**25 * MASSES[i] * r / (r.dot(r) ** 1.5 + 1e-7)
        print("----------")
        if p[0] < bbox[0] or p[0] > bbox[2] or p[1] < bbox[1] or p[1] > bbox[3]:
            return np.array([1E+40, 1E+40])
        return force

    def check_poses(self):
        s = 0
        for i in range(len(self.pos[0])):
            assert(self.check_pos(self.pos[0][i], self.pos[1][i], i))

    def update_pos(self, t):
        poses = list()
        for planet in self.planets:
            poses.append(planet.get_xy())

        poses = np.array(poses, dtype=np.float32)
        bbox = [poses[:, 0].min(), poses[:, 1].min(), poses[:, 0].max(), poses[:, 1].max()]
        masses = np.array(MASSES, dtype=np.float32)

        results = list()
        for planet in self.planets:
            start = np.array(planet.get_xy())
            f = lambda x: gravity_sum(x, poses, masses, bbox)
            result = optimize.root(f, start)

            if result['fun'].dot(result['fun']) < self.max_diff:
                results.append(result['x'])

        results = np.array(results)

        if results.shape[0] == 0:
            return

        x, y = results[:, 0].tolist(), results[:, 1].tolist()

        x0, y0 = x[0], y[0]
        while len(x) < len(self.planets):
            x.append(x0)
            y.append(y0)
        
        self.pos = [x, y]

    def clear_trajectory(self):
        pass

    def append_trajectory(self, t):
        pass

    def truncate_trajectory(self, time_limit):
        pass
        
    def clear_trajectory(self):
        self.line = list()

