from panda3d.core import Vec3, Vec4, AmbientLight, DirectionalLight, Fog

class LightingSetup:
    def __init__(self, render, win):
        self.render = render
        self.win = win

    def setup_lighting(self):
        """Setup ambient and directional lighting for realistic fabric appearance"""
        # Ambient light for overall illumination (more balanced)
        ambient_light = AmbientLight('ambient_light')
        ambient_light.setColor(Vec4(0.4, 0.4, 0.5, 1.0))  # Balanced ambient
        ambient_light_np = self.render.attachNewNode(ambient_light)
        self.render.setLight(ambient_light_np)
        
        # Primary directional light for shadows and highlights
        directional_light = DirectionalLight('directional_light')
        directional_light.setColor(Vec4(0.8, 0.8, 0.7, 1.0))  # Warm white light
        directional_light.setDirection(Vec3(-0.5, -0.5, -1.0))  # Light from top-left
        directional_light_np = self.render.attachNewNode(directional_light)
        self.render.setLight(directional_light_np)
        
        # Secondary light from the opposite side for better illumination
        directional_light2 = DirectionalLight('directional_light2')
        directional_light2.setColor(Vec4(0.3, 0.3, 0.4, 1.0))  # Cooler secondary light
        directional_light2.setDirection(Vec3(0.5, 0.5, -0.8))  # Light from bottom-right
        directional_light2_np = self.render.attachNewNode(directional_light2)
        self.render.setLight(directional_light2_np)

    def setup_environment(self):
        """Setup background and environment for better visual context"""
        # Set background color to a subtle gray
        self.win.setClearColor(Vec4(0.9, 0.9, 0.95, 1.0))
        
        # Enable fog for depth perception
        fog = Fog('fog')
        fog.setColor(Vec3(0.9, 0.9, 0.95))
        fog.setExpDensity(0.1)
        self.render.setFog(fog)
