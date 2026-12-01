import math
import configs.config as config
import utils
import datetime as dt

from canvas_geometry import CanvasGeometry
from kepler_planet import KeplerBody

class MultipleKeplerBody(KeplerBody):
    def __init__(self, name, mass, label, body_position, body_graphics, origin, show_trace, active, show_label=True):
        super().__init__(name, mass, label, body_position, body_graphics, origin, show_trace, active, show_label)

    def update_pos(self, t):
        if self.active:
            self.body_position.update_pos(t)