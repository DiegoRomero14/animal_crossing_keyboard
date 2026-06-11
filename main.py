from PyQt6.QtWidgets import QApplication

from sound_manager import SoundManager
from keyboard_listener import KeyboardListener
from ui.main_window import Ventana

app = QApplication([])

with open('ui/estilos.qss',"r") as f:
    app.setStyleSheet(f.read())

sound_manager = SoundManager()

listener = KeyboardListener(
    sound_manager
)

listener.start()

ventana = Ventana(
    sound_manager
)

ventana.show()

app.exec()