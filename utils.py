from panda3d.core import Vec3

class MassPoint:
    def __init__(self, pos):
        self.pos = Vec3(pos)
        self.prev_pos = Vec3(pos)
        self.acc = Vec3(0, 0, 0)
        self.fixed = False

    def apply_force(self, force):
            if not self.fixed:
                self.acc += force

class Spring:
    def __init__(self, a, b, rest_length, m=None):
        self.a = a
        self.b = b
        self.rest_length = rest_length
        self.m = m