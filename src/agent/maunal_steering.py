from pynput import keyboard
import math
import numpy as np

class Manual_Steering:
    def __init__(self):
        self.dpos = 2.0
        self.hover = 2.4525
        self.p = 5.0
        self.d = 2.0
        self.p_ang = 0.5
        self.d_ang = 0.2

        self.listener = keyboard.Listener(
            on_press=self.on_press,
            on_release=self.on_release
        )

        self.listener.start()

        #self.moveVector = [0,0,0,0]
        self.target_roll = 0.0
        self.target_pitch = 0.0

    def on_press(self, key):
        print(f"pressed: {key}")
        if key == keyboard.Key.space:
            print("up pressed")
            self.dpos += 0.1
        if key == keyboard.Key.shift:
            self.dpos += -0.1
        if key == keyboard.Key.up:
            self.target_pitch = 0.05
        if key == keyboard.Key.left:
            self.target_roll = -0.05
        if key == keyboard.Key.right:
            self.target_roll = 0.05
        if key == keyboard.Key.down:
            self.target_pitch = -0.05

        

    def on_release(self, key):
        print(f"released: {key}")
        if key == keyboard.Key.up:
            self.target_pitch = 0
        if key == keyboard.Key.left:
            self.target_roll = 0
        if key == keyboard.Key.right:
            self.target_roll = 0
        if key == keyboard.Key.down:
            self.target_pitch = 0
        pass



    def get_action(self, state):
        pos = state[0]
        vel = state[1]
        quat_pos = state[2]
        ang_vel = state[3]

        # HEIGHT PD
        pos_error = self.dpos - pos
        vel_error = 0.0 - vel
        corrected_power = self.p * pos_error + self.d * vel_error
        corrected_error = self.hover + corrected_power
        #######################

        roll = math.atan2(2*(quat_pos[0]*quat_pos[1]+quat_pos[2]*quat_pos[3]), 1-2*(quat_pos[1]**2 + quat_pos[2]**2)) 
        pitch = math.asin(np.clip(2*(quat_pos[0]*quat_pos[2] - quat_pos[1] * quat_pos[3]), -1, 1))

        # ROLL
        roll_error_p = self.target_roll - roll
        roll_error_d = 0.0 - ang_vel[0]
        roll_corr = self.p_ang * roll_error_p + self.d_ang * roll_error_d

        # PITCH
        pitch_error_p = self.target_pitch - pitch
        pitch_error_d = 0.0 - ang_vel[1]
        pitch_corr = self.p_ang * pitch_error_p + self.d_ang * pitch_error_d        

        action = [corrected_error - pitch_corr + roll_corr, corrected_error + pitch_corr + roll_corr, corrected_error + pitch_corr - roll_corr, corrected_error - pitch_corr - roll_corr]
        #action = [corrected_error, corrected_error, corrected_error, corrected_error]
        #print("Wektor ruchu" + action)


        return action