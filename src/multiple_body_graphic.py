
class MultipleBodyGraphic():
    def __init__(self, body_graphics):
        self.body_graphics = body_graphics
        self.orbit_graphic = None
        self.line_graphic = None
        self.t = list()

    def truncate_trajectory(self, trace_limit):
        for graphic in self.body_graphics:
            graphic.truncate_trajectory(trace_limit)

    def update_body_graphic(self, x, y, cg, t=None, trace=False):
        for i, graphic in enumerate(self.body_graphics):
            graphic.update_body_graphic(x[i], y[i], cg, t, trace)

    def update_orbit(self, cg, start_angle, a, b, c, rot_x=None, rot_y=None, additional_scale=1):
        for graphic in self.body_graphics:
            graphic.update_orbit(cg, start_angle, a, b, c, rot_x, rot_y, additional_scale)

    def update_trace_size(self, line, cg):
        for graphic in self.body_graphics:
            graphic.update_trace_size(line, cg)

    def update_size(self, x, y, cg, trace_line=None, a=None, b=None, c=None, start_angle=None, rot_x=None, rot_y=None, additional_scale=1):
        for i, graphic in enumerate(self.body_graphics):
            graphic.update_size(x[i], y[i], cg, trace_line, a, b, c, start_angle, rot_x, rot_y, additional_scale)

    def clear_trajectory(self):
        for graphic in self.body_graphics:
            graphic.clear_trajectory()

    def set_body_visible(self, visible):
        for graphic in self.body_graphics:
            graphic.set_body_visible(visible)

    def set_orbit_visible(self, visible):
        for graphic in self.body_graphics:
            graphic.set_orbit_visible(visible)

