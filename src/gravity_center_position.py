from scipy import optimize
from kepler_pos import KeplerPosition
from consts import *

import configs.config as config
import numpy as np
import time
import math

def gravity_sum(r, poses, masses, bbox, denom):
    if not isinstance(r, np.ndarray):
        return np.array([0, 0])
    r = r / denom
    delta_pos = poses - r
    k  = masses / ((delta_pos ** 2).sum(axis=-1) ** 1.5 + 1e-60)
    res_vec = delta_pos * k[:, None]

    s = np.zeros(2)
    for i in range(len(res_vec)):
        s += res_vec[i]

    penalty = 0
    if r[0] < bbox[0] or r[0] > bbox[2] or r[1] < bbox[1] or r[1] > bbox[3]:
        return np.array([1E+40, 1E+40])

    return res_vec.sum(axis=0)

class GravityCenterPosition():
    def __init__(self, planets, origin, max_diff=1E5):
        self.planets = planets
        self.max_diff = max_diff
        self.pos = [0., 0.]
        self.origin = origin
        self.line = list()
        self.orbit_changed = False
        self.previous = None
        self.max_val = 0
        self.max_delta = 2 * 1E8

    def huge_delta(self):
        if len(self.line) < 2:
            return False

        left, right = self.line[-2], self.line[-1]
        if math.sqrt((left[0] - right[0]) ** 2 + (left[1] - right[1]) ** 2) >= self.max_delta:
            return True

    def last_t(self):
        return self.line[-1][2]

    def get_xy(self):
        return self.pos

    def get_origin_coords(self):
        if not self.origin:
            return 0, 0
        else:
            x, y = self.get_xy()
            ox, oy = self.origin.get_xy()
            return x - ox, y - oy

    def check_poses(self):
        s = 0
        for i in range(len(self.pos[0])):
            assert(self.check_pos(self.pos[0][i], self.pos[1][i], i))

    def count_error(self, r, poses, masses):
        s = [0, 0]
        for i in range(len(poses)):
            r_diff = [poses[i][0] - r[0], poses[i][1] - r[1]]
            r_norm = math.sqrt(r_diff[0] ** 2 + r_diff[1] ** 2)
            k = masses[i] / r_norm ** 3
            s[0] += r_diff[0] * k
            s[1] += r_diff[1] * k

        return math.sqrt(s[0] ** 2 + s[1] ** 2) * 1E14

    def update_pos(self, t):
        poses = list()
        for planet in self.planets:
            poses.append(planet.get_xy())

        poses = np.array(poses)#, dtype=np.float32)
        bbox = np.array([poses[:, 0].min(), poses[:, 1].min(), poses[:, 0].max(), poses[:, 1].max()])
        masses = np.array(MASSES) #dtype=np.float32)

        masses_max = masses.max()
        masses = masses / masses_max

        max_r = (poses ** 2).sum(axis=-1).max()
        poses = poses / np.sqrt(max_r)
        bbox = bbox / np.sqrt(max_r)

        results = list()
        """
        for planet in self.planets:
            start = np.array(planet.get_xy())
            f = lambda x: gravity_sum(x, poses, masses, bbox)
            result = optimize.root(f, start)

            if result['fun'].dot(result['fun']) < self.max_diff:
                results.append(result['x'])
        """
        start = self.previous if self.previous is not None else np.array(self.planets[-4].get_xy())
        #print(start.dtype)
        #start = np.array(self.planets[-3].get_xy())
        f = lambda x: gravity_sum(x, poses, masses, bbox, np.sqrt(max_r))
        result = optimize.root(f, start)
        
        error = result['fun'].dot(result['fun'])
        if error >= self.max_diff:
            start = np.array(self.planets[-4].get_xy()) # -4
            result = optimize.root(f, start)
            error = result['fun'].dot(result['fun'])

        results.append(result['x'])
        results = np.array(results)

        if results.shape[0] == 0:
            return

        x, y = results[:, 0].tolist(), results[:, 1].tolist()
        """
        x0, y0 = x[0], y[0]
        while len(x) < len(self.planets):
            x.append(x0)
            y.append(y0)
        """
        self.pos = [result['x'][0], result['x'][1]]
        if error < self.max_diff:
            self.previous = results[0]
        else:
            self.previous = None

    def append_trajectory(self, t):
        x, y = self.get_origin_coords()
        self.line.append([x, y, t])

    def truncate_trajectory(self, time_limit):
        if len(self.line) < 2:
            return

        time_limit = time_limit.total_seconds() / 86400
        left_t = self.line[0][2]
        right_t = self.line[-1][2]

        while len(self.line) >= 2 and abs(left_t - right_t) > time_limit:
            self.line.pop(0)
            left_t = self.line[0][2]
        
    def clear_trajectory(self):
        self.line = list()

