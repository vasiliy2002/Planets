from scipy import optimize
from kepler_pos import KeplerPosition
from consts import *

import configs.config as config
import numpy as np
import time

class Origin():
	def get_xy(self):
		return 0, 0

def gravity_sum(r, poses, masses, bbox):
	if not isinstance(r, np.ndarray):
		return np.array([0, 0])
	delta_pos = r - poses
	k  = masses / ((delta_pos ** 2).sum(axis=-1) ** 1.5 + 1e-7)
	res_vec = delta_pos * k[:, None]

	penalty = 0
	if r[0] < bbox[0] or r[0] > bbox[2] or r[1] < bbox[1] or r[1] > bbox[3]:
		penalty += r.dot(r)
	return res_vec.sum(axis=0) + penalty

origin = Origin()
planets = list()
for i in range(len(MASSES)):
	planet = KeplerPosition(PERIODS[i], ANGLES[i], PERIHELION[i], RADIUSES[i], ECCENTRICITIES[i], origin)
	planets.append(planet)

t = config.ROOT_DATE
for planet in planets:
	planet.update_pos(t)

t0 = time.perf_counter()
poses = list()
for planet in planets:
	poses.append(planet.get_origin_coords())

poses = np.array(poses, dtype=np.float32)
bbox = [poses[:, 0].min(), poses[:, 1].min(), poses[:, 0].max(), poses[:, 1].max()]
masses = np.array(MASSES, dtype=np.float32)
#start = (poses * masses[:, np.newaxis] / masses.sum()).mean(axis=0)

for planet in planets:
	start = np.array(planet.get_origin_coords())
	print("Start: ", start)
	f = lambda x: gravity_sum(x, poses, masses, bbox)
	result = optimize.root(f, start)
	print(result)
	print("Result: ", result['x'])
	print("Error: ", f(result['x']))
	print("---------------")

print(time.perf_counter() - t0)
