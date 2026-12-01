from kepler_planet import KeplerBody
from kepler_pos import KeplerPosition
from sun_position import SunPosition
from body_graphic import BodyGraphic
from moon_position import MoonPosition
from mass_center_position import MassCenterPosition
from consts import *
from kivy.uix.label import Label
from gravity_center_position import GravityCenterPosition
from multiple_body_graphic import MultipleBodyGraphic

import configs.config as config
import math


def build_gravity_center(gm, name, canvas, planets, origin):
    grav_pos = GravityCenterPosition(planets, origin)
    body_graphics = list()
    for i in range(len(planets)):
        body_graphic = gm.create_body(canvas, name + str(i), (0, 1, 0, 0), config.PLANET_SIZE)    
        body_graphics.append(body_graphic)

    multiple_body_graphics = MultipleBodyGraphic(body_graphics)
    grav_center = KeplerBody(name, 0, None, grav_pos, multiple_body_graphics, None, False, False)

    return grav_center

def build_sun(gm, canvas, theme, add_widget):
    name = 'Солнце'
    mass = SUN_MASS

    label = Label(text=name, halign='center')
    label.text_size = label.size
    add_widget(label)

    body_position = SunPosition()
    body_graphic = gm.create_body(canvas, name, theme['SUN_COLOR'], config.PLANET_SIZE * 2,
        line_color=theme['SUN_COLOR'])

    sun = KeplerBody(name, mass, label, body_position, body_graphic, None, True, True)
    return sun

def build_planet(gm, theme, color, add_widget, w, h, canvas, name, mass, period, start_angle, perihelion_time, a, e, origin):
    c = a * e
    b = a * math.sqrt(1 - e ** 2)

    label = Label(text=name, halign='center')
    label.text_size = label.size
    add_widget(label)

    body_position = KeplerPosition(period, start_angle, perihelion_time, a, e, origin.body_position)
    body_graphics = gm.create_body(canvas, name, color,
        config.PLANET_SIZE, theme['ORBITS_COLOR'], (w/2-c-a, h/2-b, 2*a, 2*b), color, start_angle, (w/2, h/2))
    
    planet = KeplerBody(name, mass, label, body_position, body_graphics, origin, True, True)
    return planet

def build_moon(gm, canvas, name, mass, color, orbit_color, add_widget, sun, earth, w, h):
    label = Label(text=name, halign='center')
    label.text_size = label.size
    add_widget(label)

    body_position = MoonPosition(earth.body_position, sun.body_position)
    body_graphics = gm.create_body(canvas, name, color, config.PLANET_SIZE,
            orbit_color, (w/2, h/2, 100, 100), rotation_angle=0, rotation_center=(w/2, h/2))

    moon = KeplerBody(name, mass, label, body_position, body_graphics, sun, False, True)
    return moon

def build_mass_center(gm, name, canvas, color, origin, add_widget):
    color[-1] = 0

    label = Label(text=name, halign='center')
    label.text_size = label.size
    label.opacity = 0
    add_widget(label)

    body_position = MassCenterPosition(name, origin.body_position)
    body_graphics = gm.create_body(canvas, name, color, config.PLANET_SIZE,
            line_color=color)

    mass_center = KeplerBody(name, 0, label, body_position, body_graphics, origin, True, False)
    return mass_center



