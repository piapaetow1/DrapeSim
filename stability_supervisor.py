import math
from panda3d.core import Vec3

class StabilitySupervisor:
    def __init__(self, integration, discretization):
        self.integration = integration
        self.discretization = discretization
        
        # Stability parameters
        self.max_velocity = 10.0  # Maximum allowed velocity
        self.max_acceleration = 50.0  # Maximum allowed acceleration
        self.max_displacement = 0.5  # Maximum displacement per frame
        self.stability_threshold = 0.8  # Stability factor threshold
        
        # Adaptive parameters
        self.base_delta_t = 0.06
        self.base_damping = 0.0275
        self.min_delta_t = 0.01
        self.max_delta_t = 0.1
        self.min_damping = 0.01
        self.max_damping = 0.1
        
        # Monitoring variables
        self.instability_count = 0
        self.stability_history = []
        self.last_positions = []
        
        # Recovery parameters
        self.max_instability_frames = 10
        self.recovery_frames = 0
        
    def monitor_stability(self):
        """Monitor simulation stability and adjust parameters if needed"""
        current_positions = [mp.pos for mp in self.discretization.masspoints]
        current_velocities = []
        current_accelerations = []
        
        # Calculate velocities and accelerations
        for i, mp in enumerate(self.discretization.masspoints):
            if not mp.fixed:
                # Velocity from position change
                if i < len(self.last_positions):
                    velocity = (mp.pos - self.last_positions[i]).length()
                    current_velocities.append(velocity)
                
                # Acceleration magnitude
                acc_magnitude = mp.acc.length()
                current_accelerations.append(acc_magnitude)
        
        # Check for instability indicators
        instability_detected = False
        
        # Check velocity limits
        if current_velocities:
            max_velocity = max(current_velocities)
            if max_velocity > self.max_velocity:
                instability_detected = True
                print(f"Warning: High velocity detected: {max_velocity:.2f}")
        
        # Check acceleration limits
        if current_accelerations:
            max_acceleration = max(current_accelerations)
            if max_acceleration > self.max_acceleration:
                instability_detected = True
                print(f"Warning: High acceleration detected: {max_acceleration:.2f}")
        
        # Check for NaN or infinite values
        for mp in self.discretization.masspoints:
            if not mp.fixed:
                if (math.isnan(mp.pos.x) or math.isnan(mp.pos.y) or math.isnan(mp.pos.z) or
                    math.isinf(mp.pos.x) or math.isinf(mp.pos.y) or math.isinf(mp.pos.z)):
                    instability_detected = True
                    print("Warning: NaN or infinite values detected!")
                    break
        
        # Check for extreme displacements
        if self.last_positions:
            max_displacement = 0
            for i, mp in enumerate(self.discretization.masspoints):
                if i < len(self.last_positions) and not mp.fixed:
                    displacement = (mp.pos - self.last_positions[i]).length()
                    max_displacement = max(max_displacement, displacement)
            
            if max_displacement > self.max_displacement:
                instability_detected = True
                print(f"Warning: Large displacement detected: {max_displacement:.2f}")
        
        # Handle instability
        if instability_detected:
            self.instability_count += 1
            self.recovery_frames = 0
            self._apply_stability_measures()
        else:
            self.instability_count = max(0, self.instability_count - 1)
            if self.recovery_frames > 0:
                self.recovery_frames -= 1
                self._gradual_parameter_recovery()
        
        # Update history
        self.last_positions = current_positions.copy()
        self.stability_history.append(not instability_detected)
        if len(self.stability_history) > 100:  # Keep last 100 frames
            self.stability_history.pop(0)
    
    def _apply_stability_measures(self):
        """Apply stability measures when instability is detected"""
        print(f"Applying stability measures (instability count: {self.instability_count})")
        
        # Reduce time step
        new_delta_t = max(self.min_delta_t, self.integration.DELTA_T * 0.8)
        self.integration.DELTA_T = new_delta_t
        
        # Increase damping
        new_damping = min(self.max_damping, self.integration.DAMPING * 1.2)
        self.integration.DAMPING = new_damping
        
        # If still unstable, apply more aggressive measures
        if self.instability_count > 5:
            print("Applying aggressive stability measures...")
            
            # Very small time step
            self.integration.DELTA_T = self.min_delta_t
            
            # High damping
            self.integration.DAMPING = self.max_damping
            
            # Reset extreme positions
            self._reset_extreme_positions()
        
        print(f"New parameters: dt={self.integration.DELTA_T:.4f}, damping={self.integration.DAMPING:.4f}")
    
    def _gradual_parameter_recovery(self):
        """Gradually recover to normal parameters when stable"""
        if self.instability_count == 0 and self.recovery_frames == 0:
            self.recovery_frames = 20  # Gradual recovery over 20 frames
        
        if self.recovery_frames > 0:
            # Gradually increase time step
            target_dt = min(self.base_delta_t, self.integration.DELTA_T * 1.05)
            self.integration.DELTA_T = min(target_dt, self.max_delta_t)
            
            # Gradually decrease damping
            target_damping = max(self.base_damping, self.integration.DAMPING * 0.95)
            self.integration.DAMPING = max(target_damping, self.min_damping)
    
    def _reset_extreme_positions(self):
        """Reset positions that are too far from reasonable values"""
        print("Resetting extreme positions...")
        
        for mp in self.discretization.masspoints:
            if not mp.fixed:
                # Clamp position to reasonable bounds
                mp.pos.x = max(-10, min(10, mp.pos.x))
                mp.pos.y = max(-10, min(10, mp.pos.y))
                mp.pos.z = max(-5, min(5, mp.pos.z))
                
                # Reset acceleration
                mp.acc = Vec3(0, 0, 0)
                
                # Reset previous position to current position
                mp.prev_pos = mp.pos
    
    def get_stability_report(self):
        """Get a report on current stability status"""
        if not self.stability_history:
            return "No stability data available"
        
        stable_frames = sum(self.stability_history)
        total_frames = len(self.stability_history)
        stability_percentage = (stable_frames / total_frames) * 100
        
        return {
            'stability_percentage': stability_percentage,
            'instability_count': self.instability_count,
            'current_dt': self.integration.DELTA_T,
            'current_damping': self.integration.DAMPING,
            'is_stable': stability_percentage > 80
        }
    
    def force_stability(self):
        """Force the simulation into a stable state"""
        print("Forcing stability...")
        
        # Set very conservative parameters
        self.integration.DELTA_T = self.min_delta_t
        self.integration.DAMPING = self.max_damping
        
        # Reset all positions to a safe state
        for mp in self.discretization.masspoints:
            if not mp.fixed:
                # Reset to a flat position
                mp.pos.z = 0.1
                mp.prev_pos = mp.pos
                mp.acc = Vec3(0, 0, 0)
        
        self.instability_count = 0
        self.recovery_frames = 0
