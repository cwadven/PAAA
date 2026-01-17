# page. 297

# 간단하게 코드 보기
class HomeTheaterFacade(object):
    def __int__(
            self,
            amp,
            tunner,
            player,
            projector,
            screen,
            light,
            popper,
    ):
        self.amp = amp
        self.tunner = tunner
        self.player = player
        self.projector = projector
        self.screen = screen
        self.light = light
        self.popper = popper

    def watch_movie(self):
        self.light.on()
        self.light.dim(5)
        self.screen.down()
        self.amp.on()
        self.amp.set_volume(5)
        self.tunner.on()
        self.tunner.set_volume(10)
        self.player.on()
        self.player.set_volume(10)
        self.projector.on()
