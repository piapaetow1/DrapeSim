import tkinter as tk
from tkinter import ttk
from material import Material, ElasticModulus

class MaterialUI:
    def __init__(self, on_start_simulation):
        self.on_start_simulation = on_start_simulation
        self.root = tk.Tk()
        self.root.title("Fabric Simulation - Material Parameters")
        self.root.geometry("500x600")
        
        # Create main frame
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Material Properties Section
        material_frame = ttk.LabelFrame(main_frame, text="Material Properties", padding="10")
        material_frame.grid(row=0, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=5)
        
        # Weight
        ttk.Label(material_frame, text="Weight (g):").grid(row=0, column=0, sticky=tk.W, pady=2)
        self.weight_var = tk.StringVar(value="201.89")
        ttk.Entry(material_frame, textvariable=self.weight_var, width=15).grid(row=0, column=1, sticky=tk.W, padx=5)
        
        # Thickness
        ttk.Label(material_frame, text="Thickness (mm):").grid(row=1, column=0, sticky=tk.W, pady=2)
        self.thickness_var = tk.StringVar(value="0.53")
        ttk.Entry(material_frame, textvariable=self.thickness_var, width=15).grid(row=1, column=1, sticky=tk.W, padx=5)
        
        # Bending
        ttk.Label(material_frame, text="Bending (N⋅m):").grid(row=2, column=0, sticky=tk.W, pady=2)
        self.bending_var = tk.StringVar(value="3.42e-7")
        ttk.Entry(material_frame, textvariable=self.bending_var, width=15).grid(row=2, column=1, sticky=tk.W, padx=5)
        
        # Fabric Size
        ttk.Label(material_frame, text="Fabric Width (m):").grid(row=3, column=0, sticky=tk.W, pady=2)
        self.width_var = tk.StringVar(value="1.0")
        ttk.Entry(material_frame, textvariable=self.width_var, width=15).grid(row=3, column=1, sticky=tk.W, padx=5)
        
        ttk.Label(material_frame, text="Fabric Length (m):").grid(row=4, column=0, sticky=tk.W, pady=2)
        self.length_var = tk.StringVar(value="1.0")
        ttk.Entry(material_frame, textvariable=self.length_var, width=15).grid(row=4, column=1, sticky=tk.W, padx=5)
        
        # Elasticity Tests Section
        elasticity_frame = ttk.LabelFrame(main_frame, text="Elasticity Tests", padding="10")
        elasticity_frame.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=5)
        
        # Warp Elasticity
        warp_frame = ttk.Frame(elasticity_frame)
        warp_frame.grid(row=0, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=2)
        ttk.Label(warp_frame, text="Warp Direction:").grid(row=0, column=0, sticky=tk.W)
        
        ttk.Label(warp_frame, text="Stretch (%):").grid(row=1, column=0, sticky=tk.W)
        self.warp_stretch_var = tk.StringVar(value="18.47")
        ttk.Entry(warp_frame, textvariable=self.warp_stretch_var, width=10).grid(row=1, column=1, sticky=tk.W, padx=5)
        
        ttk.Label(warp_frame, text="Force (N):").grid(row=1, column=2, sticky=tk.W, padx=(10,0))
        self.warp_force_var = tk.StringVar(value="800.45")
        ttk.Entry(warp_frame, textvariable=self.warp_force_var, width=10).grid(row=1, column=3, sticky=tk.W, padx=5)
        
        ttk.Label(warp_frame, text="Length (m):").grid(row=2, column=0, sticky=tk.W)
        self.warp_length_var = tk.StringVar(value="0.2")
        ttk.Entry(warp_frame, textvariable=self.warp_length_var, width=10).grid(row=2, column=1, sticky=tk.W, padx=5)
        
        ttk.Label(warp_frame, text="Width (m):").grid(row=2, column=2, sticky=tk.W, padx=(10,0))
        self.warp_width_var = tk.StringVar(value="0.05")
        ttk.Entry(warp_frame, textvariable=self.warp_width_var, width=10).grid(row=2, column=3, sticky=tk.W, padx=5)
        
        # Weft Elasticity
        weft_frame = ttk.Frame(elasticity_frame)
        weft_frame.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=2)
        ttk.Label(weft_frame, text="Weft Direction:").grid(row=0, column=0, sticky=tk.W)
        
        ttk.Label(weft_frame, text="Stretch (%):").grid(row=1, column=0, sticky=tk.W)
        self.weft_stretch_var = tk.StringVar(value="16.62")
        ttk.Entry(weft_frame, textvariable=self.weft_stretch_var, width=10).grid(row=1, column=1, sticky=tk.W, padx=5)
        
        ttk.Label(weft_frame, text="Force (N):").grid(row=1, column=2, sticky=tk.W, padx=(10,0))
        self.weft_force_var = tk.StringVar(value="1063.85")
        ttk.Entry(weft_frame, textvariable=self.weft_force_var, width=10).grid(row=1, column=3, sticky=tk.W, padx=5)
        
        ttk.Label(weft_frame, text="Length (m):").grid(row=2, column=0, sticky=tk.W)
        self.weft_length_var = tk.StringVar(value="0.2")
        ttk.Entry(weft_frame, textvariable=self.weft_length_var, width=10).grid(row=2, column=1, sticky=tk.W, padx=5)
        
        ttk.Label(weft_frame, text="Width (m):").grid(row=2, column=2, sticky=tk.W, padx=(10,0))
        self.weft_width_var = tk.StringVar(value="0.05")
        ttk.Entry(weft_frame, textvariable=self.weft_width_var, width=10).grid(row=2, column=3, sticky=tk.W, padx=5)
        
        # Diagonal Elasticity
        diagonal_frame = ttk.Frame(elasticity_frame)
        diagonal_frame.grid(row=2, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=2)
        ttk.Label(diagonal_frame, text="Diagonal Direction:").grid(row=0, column=0, sticky=tk.W)
        
        ttk.Label(diagonal_frame, text="Stretch (%):").grid(row=1, column=0, sticky=tk.W)
        self.diagonal_stretch_var = tk.StringVar(value="47.36")
        ttk.Entry(diagonal_frame, textvariable=self.diagonal_stretch_var, width=10).grid(row=1, column=1, sticky=tk.W, padx=5)
        
        ttk.Label(diagonal_frame, text="Force (N):").grid(row=1, column=2, sticky=tk.W, padx=(10,0))
        self.diagonal_force_var = tk.StringVar(value="759.64")
        ttk.Entry(diagonal_frame, textvariable=self.diagonal_force_var, width=10).grid(row=1, column=3, sticky=tk.W, padx=5)
        
        ttk.Label(diagonal_frame, text="Length (m):").grid(row=2, column=0, sticky=tk.W)
        self.diagonal_length_var = tk.StringVar(value="0.2")
        ttk.Entry(diagonal_frame, textvariable=self.diagonal_length_var, width=10).grid(row=2, column=1, sticky=tk.W, padx=5)
        
        ttk.Label(diagonal_frame, text="Width (m):").grid(row=2, column=2, sticky=tk.W, padx=(10,0))
        self.diagonal_width_var = tk.StringVar(value="0.05")
        ttk.Entry(diagonal_frame, textvariable=self.diagonal_width_var, width=10).grid(row=2, column=3, sticky=tk.W, padx=5)
        
        # Buttons
        button_frame = ttk.Frame(main_frame)
        button_frame.grid(row=2, column=0, columnspan=2, pady=10)
        
        ttk.Button(button_frame, text="Start Simulation", command=self.start_simulation).grid(row=0, column=0, padx=5)
        ttk.Button(button_frame, text="Reset to Defaults", command=self.reset_defaults).grid(row=0, column=1, padx=5)
        ttk.Button(button_frame, text="Exit", command=self.root.quit).grid(row=0, column=2, padx=5)
        
        # Configure grid weights
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(0, weight=1)
        
    def get_material_parameters(self):
        """Get material parameters from UI"""
        try:
            # Get basic material properties
            weight = float(self.weight_var.get())
            thickness = float(self.thickness_var.get())
            bending = float(self.bending_var.get())
            width = float(self.width_var.get())
            length = float(self.length_var.get())
            
            # Get elasticity parameters
            warp_stretch = float(self.warp_stretch_var.get())
            warp_force = float(self.warp_force_var.get())
            warp_length = float(self.warp_length_var.get())
            warp_width = float(self.warp_width_var.get())
            
            weft_stretch = float(self.weft_stretch_var.get())
            weft_force = float(self.weft_force_var.get())
            weft_length = float(self.weft_length_var.get())
            weft_width = float(self.weft_width_var.get())
            
            diagonal_stretch = float(self.diagonal_stretch_var.get())
            diagonal_force = float(self.diagonal_force_var.get())
            diagonal_length = float(self.diagonal_length_var.get())
            diagonal_width = float(self.diagonal_width_var.get())
            
            # Create elasticity moduli
            elasticity_warp = ElasticModulus.from_stretch_test(
                thickness, warp_stretch, warp_force, warp_length, warp_width
            )
            elasticity_weft = ElasticModulus.from_stretch_test(
                thickness, weft_stretch, weft_force, weft_length, weft_width
            )
            elasticity_diagonal = ElasticModulus.from_stretch_test(
                thickness, diagonal_stretch, diagonal_force, diagonal_length, diagonal_width
            )
            
            # Create material
            material = Material(weight, thickness, elasticity_warp, elasticity_weft, elasticity_diagonal, bending)
            
            return material, width, length
            
        except ValueError as e:
            tk.messagebox.showerror("Error", f"Invalid input: {e}")
            return None
    
    def start_simulation(self):
        """Start simulation with current parameters"""
        result = self.get_material_parameters()
        if result is not None:
            material, width, length = result
            self.root.withdraw()  # Hide the UI
            self.on_start_simulation(material, width, length)
    
    def reset_defaults(self):
        """Reset all fields to default values"""
        self.weight_var.set("201.89")
        self.thickness_var.set("0.53")
        self.bending_var.set("3.42e-7")
        self.width_var.set("1.0")
        self.length_var.set("1.0")
        
        self.warp_stretch_var.set("18.47")
        self.warp_force_var.set("800.45")
        self.warp_length_var.set("0.2")
        self.warp_width_var.set("0.05")
        
        self.weft_stretch_var.set("16.62")
        self.weft_force_var.set("1063.85")
        self.weft_length_var.set("0.2")
        self.weft_width_var.set("0.05")
        
        self.diagonal_stretch_var.set("47.36")
        self.diagonal_force_var.set("759.64")
        self.diagonal_length_var.set("0.2")
        self.diagonal_width_var.set("0.05")
    
    def run(self):
        """Run the UI"""
        self.root.mainloop()
