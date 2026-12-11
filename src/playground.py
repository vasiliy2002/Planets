import torch
from kepler_pos import KeplerPosition
from consts import *
import configs.config as config
import numpy as np

# Применить метод Ньютона

class Origin():
	def get_xy(self):
		return 0, 0

def gravity_sum(r, poses, masses):
	delta_pos = r - poses
	k  = masses / ((delta_pos ** 2).sum(axis=-1) ** 1.5 + 1e-7)
	res_vec = delta_pos * k[:, None]
	return (res_vec.sum(axis=0) ** 2).sum(axis=-1)

torch.manual_seed(1)

origin = Origin()
planets = list()
for i in range(len(MASSES)):
	planet = KeplerPosition(PERIODS[i], ANGLES[i], PERIHELION[i], RADIUSES[i], ECCENTRICITIES[i], origin)
	planets.append(planet)

t = config.ROOT_DATE
for planet in planets:
	planet.update_pos(t)

r = torch.Tensor(RADIUSES)
mu, d = r.mean(), r.std()
start_planet_i = 0

start_planet = planets[start_planet_i]
w = (torch.Tensor(np.array(start_planet.get_origin_coords(), dtype=np.float32)) - mu) / d


learning_rate = 0.05
epochs = 20

planets_xy = list()
masses = torch.tensor(MASSES) / max(MASSES)

for planet in planets:
	planets_xy.append(planet.get_origin_coords())

planets_xy = (torch.tensor(planets_xy) - mu) / d

w = planets_xy.mean(axis=0)
print("w = ", w)
w.requires_grad_()
for epoch in range(epochs):
	loss = gravity_sum(w, planets_xy, masses)
	loss.backward()

	with torch.no_grad():
		w -= learning_rate * w.grad
		w.grad.zero_()

	print("Epoch: ", epoch, " Loss: ", loss.item())

print(w)
print(w * d + mu)
print(gravity_sum(w*d + mu, planets_xy * d + mu, masses * max(MASSES)))

res_vec = torch.zeros(2)
for i, planet in enumerate(planets):
	planet_pos = torch.Tensor(np.array(start_planet.get_origin_coords(), dtype=np.float32))
	res_vec += (planet_pos - w*d - mu) * MASSES[i] * max(MASSES) / ((planet_pos - w * d - mu) ** 2).sum(axis=-1) ** 1.5

print(res_vec)
print((res_vec ** 2).sum(axis=-1))


