from material import Material, ElasticModulus
from discretization import Discretization
from forces import ForceCalculator
from integration import VerletIntegration
from camera_controller import CameraController
from lighting_setup import LightingSetup
from fabric_renderer import FabricRenderer
from material_ui import MaterialUI
from stability_supervisor import StabilitySupervisor
from direct.showbase.ShowBase import ShowBase
from direct.task import Task

GRAVITY = -9.81

class ClothSim(ShowBase):
    def __init__(self, material=None, width_m=1.0, length_m=1.0):
        super().__init__()

        self.disableMouse()

        self.width_m = width_m
        self.length_m = length_m

        # Setup camera controls
        self.camera_controller = CameraController(self.camera, self.render, self)
        self.camera_controller.setup_controls()
        self.camera_controller.update_camera_position()
        
        # Setup lighting
        self.lighting = LightingSetup(self.render, self.win)
        self.lighting.setup_lighting()
        self.lighting.setup_environment()

        # Use provided material or default
        if material is None:
            self.elasticity_warp = ElasticModulus.from_stretch_test(0.53, 18.4696830775846, 800.451879882812, 0.2, 0.05)
            self.elasticity_weft = ElasticModulus.from_stretch_test(0.53, 16.6243462267981, 1063.84763183594, 0.2, 0.05)
            self.elasticity_diagonal = ElasticModulus.from_stretch_test(0.53, 47.3562046658877, 759.637414550781, 0.2, 0.05)
            self.material = Material(201.89, 0.53, self.elasticity_warp, self.elasticity_weft, self.elasticity_diagonal, 3.42e-7)
        else:
            self.material = material

        self.area = Discretization(self.material, self.width_m, self.length_m)
        self.area.fix_masspoints(4)
        self.force_calculator = ForceCalculator(self.area)
        self.verlet = VerletIntegration()

        # Setup fabric renderer
        self.fabric_renderer = FabricRenderer(self.render, self.area)
        self.fabric_renderer.build_geometry()
        
        # Setup stability supervisor
        self.stability_supervisor = StabilitySupervisor(self.verlet, self.area)

        self.taskMgr.add(self.update_simulation, "SimUpdate")

    def update_simulation(self, task):
        # Handle continuous camera movement and mouse rotation
        self.camera_controller.update_continuous_movement()
        self.camera_controller.update_mouse_rotation()
        
        # Monitor stability before simulation step
        self.stability_supervisor.monitor_stability()
        
        # 1. Gravitation & Springkräfte
        self.force_calculator.apply_all_forces()

        # Verlet
        self.verlet.update_position(self.area.masspoints)      

        # 3. Update geometry (positions, normals, texture coordinates)
        self.fabric_renderer.update_geometry()

        return Task.cont


def start_simulation_with_material(material, width, length):
    """Start simulation with the provided material"""
    sim = ClothSim(material, width, length)
    sim.run()

if __name__ == "__main__":
    # Create and run the material parameter UI
    ui = MaterialUI(start_simulation_with_material)
    ui.run()