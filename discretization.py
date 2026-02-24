from utils import MassPoint, Spring
from material import Material
from typing import List

class Discretization:
    def __init__(self, material:Material, width_m, length_m):
        self.material = material
        
        self.width_m = width_m
        self.length_m = length_m
        self.res_weft = 10 # Increased resolution for smoother fabric
        self.res_warp = 10
        self.x_spacing = self.length_m / (self.res_weft - 1)
        self.y_spacing = self.width_m / (self.res_warp - 1)

        self.masspoints: List[MassPoint] = []
        self.springs_warp: List[Spring] = [] #Kette - vertikale Federn
        self.springs_weft: List[Spring] = [] #Schuss - horizontale Federn
        self.springs_shear1: List[Spring] = [] #45° zur Kettrichtung
        self.springs_shear2: List[Spring] = [] #135° zur Kettrichtung
        self.springs_bend_warp: List[Spring] = []
        self.springs_bend_weft: List[Spring] = []

        self.init_masspoints()
        self.init_springs_warp()
        self.init_springs_weft()
        self.init_springs_shear1()
        self.init_springs_shear2()
        self.init_springs_bend_warp()
        self.init_springs_bend_weft()

        self.all_springs = (
            self.springs_warp +
            self.springs_weft +
            self.springs_shear1 +
            self.springs_shear2 +
            self.springs_bend_warp +
            self.springs_bend_weft
        )

    def init_masspoints(self):
        for i in range(self.res_warp):
            for j in range(self.res_weft):
                x = j * self.x_spacing
                y = i * self.y_spacing
                z = self.material.thickness_m
                mp = MassPoint((x, y, z))
                self.masspoints.append(mp)
    
    def get_mp_index(self, warp, weft):
        return warp * self.res_weft + weft
    
    def append_spring(self, a_idx, b_idx, spring_list, m_idx=None):
        a = self.masspoints[a_idx]
        b = self.masspoints[b_idx]
        m = self.masspoints[m_idx] if m_idx is not None else None
        dist = (a.pos - b.pos).length()
        if m is None:
            spring = Spring(a, b, dist)
        else:
            spring = Spring(a, b, dist, m)
        spring_list.append(spring)

    def init_springs_warp(self):
        for i in range(self.res_warp - 1):
            for j in range(self.res_weft):
                a_idx = i * self.res_weft + j
                b_idx = (i + 1) * self.res_weft + j
                self.append_spring(a_idx, b_idx, self.springs_warp)

    def init_springs_weft(self):
        for i in range(self.res_warp):
            for j in range(self.res_weft - 1):
                a_idx = i * self.res_weft + j
                b_idx = a_idx + 1
                self.append_spring(a_idx, b_idx, self.springs_weft)

    def init_springs_shear1(self):
        for i in range(self.res_warp - 1):
            for j in range(self.res_weft - 1):
                a_idx = i * self.res_weft + j
                b_idx = (i + 1) * self.res_weft + j + 1
                self.append_spring(a_idx, b_idx, self.springs_shear1)

    def init_springs_shear2(self):
        for i in range(self.res_warp - 1):
            for j in range(self.res_weft - 1):
                a_idx = i * self.res_weft + j + 1
                b_idx = (i + 1) * self.res_weft + j
                self.append_spring(a_idx, b_idx, self.springs_shear2)

    def init_springs_bend_warp(self):
        for i in range(self.res_warp - 2):
            for j in range(self.res_weft):
                a_idx = i * self.res_weft + j
                b_idx = (i + 2) * self.res_weft + j   
                m_idx = (i + 1) * self.res_weft + j
                self.append_spring(a_idx, b_idx, self.springs_bend_warp, m_idx)

    def init_springs_bend_weft(self):
        for i in range(self.res_warp):
            for j in range(self.res_weft - 2):
                a_idx = i * self.res_weft + j
                b_idx = a_idx + 2
                m_idx = a_idx + 1
                self.append_spring(a_idx, b_idx, self.springs_bend_weft, m_idx)

    def fix_masspoints(self, amount):
        rows = self.res_warp
        cols = self.res_weft
        for i in range(amount):
            for j in range(amount):
                idx = int(((rows - amount) / 2 + i) * cols + (cols - amount) / 2 + j)
                self.masspoints[idx].fixed = True

