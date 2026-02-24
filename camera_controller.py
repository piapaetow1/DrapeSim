from panda3d.core import Vec3
import math


class CameraController:
    def __init__(self, camera, render, base):
        self.camera = camera
        self.render = render
        self.base = base
        
        # Camera movement variables
        self.camera_distance = 2.0
        self.camera_angle_h = 0
        self.camera_angle_p = -15
        self.camera_target = Vec3(0.5, 0.5, 0)  # Center of fabric
        
        # Mouse rotation variables
        self.mouse_rotating = False
        self.last_mouse_pos = None
        
        # Continuous movement variables
        self.keys_pressed = {
            'forward': False,
            'backward': False,
            'left': False,
            'right': False,
            'up': False,
            'down': False
        }
        self.movement_speed = 0.05  # Slower for smoother movement

    def setup_controls(self):
        """Setup mouse and keyboard controls for camera movement"""
        # Continuous keyboard controls (key down/up events)
        self.base.accept("w", self.start_movement, ["forward"])
        self.base.accept("w-up", self.stop_movement, ["forward"])
        self.base.accept("s", self.start_movement, ["backward"])
        self.base.accept("s-up", self.stop_movement, ["backward"])
        self.base.accept("a", self.start_movement, ["left"])
        self.base.accept("a-up", self.stop_movement, ["left"])
        self.base.accept("d", self.start_movement, ["right"])
        self.base.accept("d-up", self.stop_movement, ["right"])
        self.base.accept("q", self.start_movement, ["up"])
        self.base.accept("q-up", self.stop_movement, ["up"])
        self.base.accept("e", self.start_movement, ["down"])
        self.base.accept("e-up", self.stop_movement, ["down"])
        
        # Arrow keys for continuous movement
        self.base.accept("arrow_up", self.start_movement, ["up"])
        self.base.accept("arrow_up-up", self.stop_movement, ["up"])
        self.base.accept("arrow_down", self.start_movement, ["down"])
        self.base.accept("arrow_down-up", self.stop_movement, ["down"])
        self.base.accept("arrow_left", self.start_movement, ["left"])
        self.base.accept("arrow_left-up", self.stop_movement, ["left"])
        self.base.accept("arrow_right", self.start_movement, ["right"])
        self.base.accept("arrow_right-up", self.stop_movement, ["right"])
        
        # Mouse controls for rotation
        self.base.accept("mouse1", self.start_mouse_rotation)
        self.base.accept("mouse1-up", self.stop_mouse_rotation)
        
        # Mouse wheel for zoom
        self.base.accept("wheel_up", self.zoom_camera, ["in"])
        self.base.accept("wheel_down", self.zoom_camera, ["out"])
        
        # ESC key to exit
        self.base.accept("escape", self.exit_simulation)
        
        # Stability controls
        self.base.accept("f1", self.print_stability_report)
        self.base.accept("f2", self.force_stability)

    def start_movement(self, direction):
        """Start continuous movement in a direction"""
        self.keys_pressed[direction] = True

    def stop_movement(self, direction):
        """Stop continuous movement in a direction"""
        self.keys_pressed[direction] = False

    def move_camera(self, direction):
        """Move camera based on keyboard input (legacy method)"""
        if direction == "forward":
            self.camera_distance -= self.movement_speed
        elif direction == "backward":
            self.camera_distance += self.movement_speed
        elif direction == "left":
            self.camera_angle_h -= 2
        elif direction == "right":
            self.camera_angle_h += 2
        elif direction == "up":
            self.camera_angle_p += 2
        elif direction == "down":
            self.camera_angle_p -= 2
        
        # Clamp camera distance and angles
        self.camera_distance = max(0.5, min(5.0, self.camera_distance))
        self.camera_angle_p = max(-80, min(80, self.camera_angle_p))
        
        self.update_camera_position()

    def zoom_camera(self, direction):
        """Zoom camera in or out"""
        zoom_speed = 0.2
        if direction == "in":
            self.camera_distance -= zoom_speed
        elif direction == "out":
            self.camera_distance += zoom_speed
        
        # Clamp camera distance
        self.camera_distance = max(0.5, min(5.0, self.camera_distance))
        self.update_camera_position()

    def start_mouse_rotation(self):
        """Start mouse rotation"""
        self.mouse_rotating = True
        if self.base.mouseWatcherNode.hasMouse():
            self.last_mouse_pos = self.base.mouseWatcherNode.getMouse()

    def stop_mouse_rotation(self):
        """Stop mouse rotation"""
        self.mouse_rotating = False

    def update_camera_position(self):
        """Update camera position based on angles and distance"""
        # Convert angles to radians
        h_rad = math.radians(self.camera_angle_h)
        p_rad = math.radians(self.camera_angle_p)
        
        # Calculate camera position
        x = self.camera_target.x + self.camera_distance * math.cos(p_rad) * math.sin(h_rad)
        y = self.camera_target.y + self.camera_distance * math.cos(p_rad) * math.cos(h_rad)
        z = self.camera_target.z + self.camera_distance * math.sin(p_rad)
        
        self.camera.setPos(x, y, z)
        self.camera.lookAt(self.camera_target)

    def update_continuous_movement(self):
        """Handle continuous camera movement based on pressed keys"""
        movement_occurred = False
        
        if self.keys_pressed['forward']:
            self.camera_distance -= self.movement_speed
            movement_occurred = True
        if self.keys_pressed['backward']:
            self.camera_distance += self.movement_speed
            movement_occurred = True
        if self.keys_pressed['left']:
            self.camera_angle_h -= 2
            movement_occurred = True
        if self.keys_pressed['right']:
            self.camera_angle_h += 2
            movement_occurred = True
        if self.keys_pressed['up']:
            self.camera_angle_p += 2
            movement_occurred = True
        if self.keys_pressed['down']:
            self.camera_angle_p -= 2
            movement_occurred = True
        
        if movement_occurred:
            # Clamp camera distance and angles
            self.camera_distance = max(0.5, min(5.0, self.camera_distance))
            self.camera_angle_p = max(-80, min(80, self.camera_angle_p))
            self.update_camera_position()

    def update_mouse_rotation(self):
        """Handle mouse rotation in update loop"""
        if self.mouse_rotating:
            try:
                if self.base.mouseWatcherNode.hasMouse():
                    current_mouse = self.base.mouseWatcherNode.getMouse()
                    if self.last_mouse_pos is not None:
                        dx = current_mouse.x - self.last_mouse_pos.x
                        dy = current_mouse.y - self.last_mouse_pos.y
                        
                        # Update camera angles based on mouse movement
                        self.camera_angle_h += dx * 100
                        self.camera_angle_p += dy * 100
                        self.camera_angle_p = max(-80, min(80, self.camera_angle_p))
                        
                        self.update_camera_position()
                    
                    self.last_mouse_pos = current_mouse
            except:
                # If mouse handling fails, just disable rotation
                self.mouse_rotating = False

    def exit_simulation(self):
        """Exit the simulation"""
        self.base.userExit()
    
    def print_stability_report(self):
        """Print current stability report"""
        if hasattr(self.base, 'stability_supervisor'):
            report = self.base.stability_supervisor.get_stability_report()
            print(f"\n=== Stability Report ===")
            print(f"Stability: {report['stability_percentage']:.1f}%")
            print(f"Instability Count: {report['instability_count']}")
            print(f"Current dt: {report['current_dt']:.4f}")
            print(f"Current damping: {report['current_damping']:.4f}")
            print(f"Is Stable: {report['is_stable']}")
            print("=======================\n")
        else:
            print("Stability supervisor not available")
    
    def force_stability(self):
        """Force simulation into stable state"""
        if hasattr(self.base, 'stability_supervisor'):
            print("Forcing stability...")
            self.base.stability_supervisor.force_stability()
        else:
            print("Stability supervisor not available")
