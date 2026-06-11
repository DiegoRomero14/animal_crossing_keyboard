from PyQt6.QtWidgets import (
    QWidget,
    QLabel,
    QPushButton,
    QVBoxLayout,
    QSlider
)

from PyQt6.QtGui import (
    QPixmap,
    QIcon
)

from PyQt6.QtCore import Qt


class Ventana(QWidget):

    def __init__(self, sound_manager):
        super().__init__()

        self.sound_manager = sound_manager

        self.setWindowTitle(
            "Animal Crossing Keyboard"
        )

        self.setWindowIcon(
            QIcon("assets/icono.png")
        )

        self.resize(500, 500)

        # Layout principal
        layout = QVBoxLayout()
        layout.setSpacing(15)

        # Imagen decorativa
        self.imagen = QLabel()

        pixmap = QPixmap(
            "assets/fondo.png"
        )

        self.imagen.setPixmap(
            pixmap.scaled(
                250,
                250,
                Qt.AspectRatioMode.KeepAspectRatio,
                Qt.TransformationMode.SmoothTransformation
            )
        )

        self.imagen.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        # Título
        titulo = QLabel(
            "🎵 Animal Crossing Keyboard"
        )

        titulo.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        # Texto del volumen
        self.volumen_label = QLabel(
            "🔊 Volumen: 100%"
        )

        self.volumen_label.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        # Slider
        self.slider = QSlider(
            Qt.Orientation.Horizontal
        )

        self.slider.setRange(0, 100)
        self.slider.setValue(100)

        self.slider.valueChanged.connect(
            self.cambiar_volumen
        )

        # Botón activar/desactivar
        self.boton = QPushButton(
            "Desactivar sonido"
        )

        self.boton.clicked.connect(
            self.toggle_sonido
        )

        # Estado
        self.estado_label = QLabel(
            "🟢 Sonido activado"
        )

        self.estado_label.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        # Agregar widgets
        layout.addWidget(self.imagen)
        layout.addWidget(titulo)
        layout.addWidget(self.volumen_label)
        layout.addWidget(self.slider)
        layout.addWidget(self.estado_label)
        layout.addWidget(self.boton)

        self.setLayout(layout)

    def cambiar_volumen(self, valor):

        self.sound_manager.set_volume(
            valor
        )

        self.volumen_label.setText(
            f"🔊 Volumen: {valor}%"
        )

    def toggle_sonido(self):

        self.sound_manager.toggle()

        if self.sound_manager.enabled:

            self.estado_label.setText(
                "🟢 Sonido activado"
            )

            self.boton.setText(
                "Desactivar sonido"
            )

        else:

            self.estado_label.setText(
                "🔴 Sonido desactivado"
            )

            self.boton.setText(
                "Activar sonido"
            )