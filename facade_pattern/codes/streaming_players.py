class StreamingPlayer:
    def on(self):
        print("StreamingPlayer on")

    def off(self):
        print("StreamingPlayer off")

    def play(self, movie):
        print(f"StreamingPlayer play {movie}")

    def stop(self):
        print("StreamingPlayer stop")

    def pause(self):
        print("StreamingPlayer pause")

    def set_surround_audio(self):
        print("StreamingPlayer set surround audio")

    def set_two_channel_audio(self):
        print("StreamingPlayer set two channel audio")
