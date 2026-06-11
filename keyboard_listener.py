from pynput import keyboard

class KeyboardListener:
    def __init__(self, sound_manager):
        self.sound_manager = sound_manager
        self.listener = keyboard.Listener(
            on_press=self.on_press
        )

    def on_press(self, key):
        try:
            tecla = key.char.lower()
            self.sound_manager.play(tecla)
        except AttributeError:
            pass

    def start(self):
        self.listener.start()