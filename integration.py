from utils import MassPoint
from panda3d.core import Vec3
from typing import List

DAMPING = 0.0275 # Dämpfungskoeffizient c
DELTA_T = 0.06 # Zeitdifferenz delta t zwischen 2 frames

class VerletIntegration:
    def __init__(self):
        self.DAMPING = DAMPING
        self.DELTA_T = DELTA_T

    def update_position(self, masspoints: List[MassPoint]):
        for mp in masspoints:
            if mp.fixed:
                mp.acc = Vec3(0, 0, 0)
                continue

            #Verlet-Formel mit Dämpfung
            velocity = (mp.pos - mp.prev_pos) * (1 - self.DAMPING)
            pos_new = mp.pos + velocity + mp.acc * self.DELTA_T * self.DELTA_T

            #Update Position
            mp.prev_pos = mp.pos
            mp.pos = pos_new

            #Beschleunigung zurücksetzen
            mp.acc = Vec3(0, 0, 0)


