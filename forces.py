from utils import MassPoint, Spring
from discretization import Discretization
import math
from panda3d.core import Vec3
from typing import List

GRAVITY = -9.81

class ForceCalculator:
    def __init__(self, area:Discretization):
        self.d = area

        self.get_mass_per_point()
        
    def apply_all_forces(self):
        self.apply_gravity()
        self.apply_elasticity(self.d.springs_warp, self.d.material.elastic_modulus_warp)
        self.apply_elasticity(self.d.springs_weft, self.d.material.elastic_modulus_weft)
        self.apply_elasticity(self.d.springs_shear1, self.d.material.elastic_modulus_diagonal)
        self.apply_elasticity(self.d.springs_shear2, self.d.material.elastic_modulus_diagonal)
        self.apply_bending(self.d.springs_bend_warp)
        self.apply_bending(self.d.springs_bend_weft)

    def get_mass_per_point(self):
        area_total = self.d.width_m * self.d.length_m
        mass_total = self.d.material.weight_kg * area_total
        num_mp = len(self.d.masspoints)
        return mass_total / num_mp
    
    def apply_gravity(self):
        mass = self.get_mass_per_point()
        gravity = Vec3(0, 0, GRAVITY)
        force = gravity * mass
        for mp in self.d.masspoints:
            mp.apply_force(force)

    def apply_elasticity(self, springs: List[Spring], modulus):
        for spring in springs:
            a: MassPoint = spring.a
            b: MassPoint = spring.b
            delta = b.pos - a.pos
            length = delta.length()
            if length == 0:
                continue
            direction = delta.normalized()
            delta_l = length - spring.rest_length
            strain = delta_l / spring.rest_length
            if spring in self.d.springs_warp:
                cross_section = self.d.x_spacing * self.d.material.thickness_m
            elif spring in self.d.springs_weft:
                cross_section = self.d.y_spacing * self.d.material.thickness_m
            elif spring in self.d.springs_shear1 or spring in self.d.springs_shear2:
                spacing_x = self.d.x_spacing
                spacing_y = self.d.y_spacing
                cross_section = (spacing_x * spacing_y) / math.sqrt(spacing_x**2 + spacing_y**2) * self.d.material.thickness_m

            force_magnitude = modulus * cross_section * strain
            f = direction * force_magnitude

            a.apply_force(f * self.get_mass_per_point())
            b.apply_force((f * -1) * self.get_mass_per_point())


    def apply_bending(self, springs: List[Spring]):
        for spring in springs:
            v1 = (spring.a.pos - spring.m.pos).normalized() #Einheitsvektor, Länge 1
            v2 = (spring.b.pos - spring.m.pos).normalized()
            dot = v1.dot(v2) # Skalarprodukt
            dot = max(-1.0, min(1.0, dot))
            angle = math.acos(dot)
            delta_angle = angle - math.pi # Abweichung vom Idealwinkel 180°

            len1 = (spring.a.pos - spring.m.pos).length()
            len2 = (spring.b.pos - spring.m.pos).length()
            avg_len = 0.5 * (len1 + len2)
            force_magnitude = self.d.material.bend * (delta_angle / (avg_len * avg_len))

            normal = v2.cross(v1).normalized()
            dir_a = normal.cross(v1).normalized()
            dir_b = normal.cross(v2).normalized()

            f_a = dir_a * force_magnitude
            f_b = dir_b * force_magnitude
            f_m = -(f_a + f_b) # Gegenkraft

            spring.a.apply_force(f_a)
            spring.b.apply_force(f_b)
            spring.m.apply_force(f_m)