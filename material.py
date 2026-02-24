class ElasticModulus:
    @staticmethod
    def from_stretch_test(thickness_mm, stretch_percent, force_N, length_m, width_m):
        thickness_m = thickness_mm / 1000
        delta_l = (stretch_percent / 100) * length_m
        A = width_m * thickness_m
        E = (force_N * length_m) / (A * delta_l)
        return E
    
class ShearModulus:
    @staticmethod
    def from_shear_test(force_N, width_m, length_m, shear_angle_rad):
        area = width_m * length_m
        G = force_N / (area * shear_angle_rad)
        return G

class Material:
    def __init__(self, weight_g, thickness_mm, elasticity_warp, elasticity_weft, elasticity_diagonal, bend):
        self.weight_kg = weight_g / 1000
        self.thickness_m = thickness_mm / 1000
        self.elastic_modulus_warp = elasticity_warp
        self.elastic_modulus_weft = elasticity_weft
        self.elastic_modulus_diagonal = elasticity_diagonal
        self.bend = bend