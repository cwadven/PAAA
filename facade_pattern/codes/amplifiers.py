class Amplifier(object):
    def __init__(self):
        self.streaming_player = None

    def on(self):
        print("Amplifier on")

    def off(self):
        print("Amplifier off")

    def set_streaming_player(self, streaming_player):
        self.streaming_player = streaming_player

    def set_surround_sound(self):
        print("Amplifier set surround sound")

    def set_tuner(self, tuner):
        print(f"Amplifier set tuner to {tuner.name}")

    def set_volume(self, volume):
        print(f"Amplifier set volume to {volume}")

    def set_stereo_sound(self):
        print("Amplifier set stereo sound")
