from pynput import keyboard

class Manual_Steering:
    def __init__(self):
        self.dpos = 2.0
        self.hover = 2.4525
        self.p = 5.0
        self.d = 2.0

        self.listener = keyboard.Listener(
            on_press=self.on_press,
            on_release=self.on_release
        )

        self.listener.start()

        self.moveVector = [0,0,0,0]

    def on_press(self, key):
        print(f"pressed: {key}")
        if key == keyboard.Key.space:
            print("up pressed")
            self.hover += 0.1
        if key == keyboard.Key.shift:
            self.hover += -0.1
        if key == keyboard.Key.up:
            self.moveVector[0] = 0.01
            self.moveVector[1] = 0.01
        if key == keyboard.Key.left:
            self.moveVector[1] = 0.05
        if key == keyboard.Key.right:
            self.moveVector[2] = 0.05
        if key == keyboard.Key.down:
            self.moveVector[3] = 0.05

        

    def on_release(self, key):
        print(f"released: {key}")
        if key == keyboard.Key.up:
            self.moveVector[0] = 0
            self.moveVector[1] = 0
        if key == keyboard.Key.left:
            self.moveVector[1] = 0
        if key == keyboard.Key.right:
            self.moveVector[2] = 0
        if key == keyboard.Key.down:
            self.moveVector[3] = 0
        pass



    def get_action(self, state):
        pos = state[0]
        vel = state[1]

        pos_error = self.dpos - pos
        vel_error = 0.0 - vel

        corrected_power = self.p * pos_error + self.d * vel_error
        corrected_error = self.hover + corrected_power

        #action = [corrected_error, corrected_error, corrected_error, corrected_error]
        action = [corrected_error + v for v in self.moveVector]

        #print("Wektor ruchu" + action)


        return action