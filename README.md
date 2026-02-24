# DrapeSim - Textile Simulation

DrapeSim is a textile simulation built with in python using the Panda3D engine.     
It models fabric behavior using physically measured textile parameters (for example: fabric weight, thickness, and directional elastic moduli from stretch tests in warp, weft, and diagonal directions).

## Features
- Physically inspired textile behavior
- Material parameter input UI
- Real-time fabric rendering with lighting
- Camera controls for scene navigation 
- Verlet-based simulation update loop

## Requirements
- Python 3
- Panda3D (install this first)
- Tkinter (usually included with standard Python installs)

## Installation
1. Clone the repository:
```bash
git clone git@github.com:piapaetow1/DrapeSim.git DrapeSim
cd DrapeSim
```

2. Install Panda3D:
```bash
pip install panda3d
```

## Run
Start the app with either command:
```bash
python main.py
```
or
```bash
python3 main.py
```

The material UI opens first. Enter your textile parameters, then launch the simulation.     
You can navigate through the simulation using the arrow keys. You can also zoom.