import sys
from PyQt6.QtWidgets import QApplication, QMainWindow
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QKeyEvent
from PyQt6.uic import loadUi

# 5 Задание
class UFOController(QMainWindow):
    def __init__(self):
        super().__init__()
        loadUi('UFO.ui', self)

        self.ufo_x = 360
        self.ufo_y = 260
        self.move_step = 20
        # Установка политики фокуса ввода
        self.setFocusPolicy(Qt.FocusPolicy.StrongFocus)

    def update_position(self):
        if self.ufo_x > self.width():
            self.ufo_x = -self.ufo_label.width()
        elif self.ufo_x < -self.ufo_label.width():
            self.ufo_x = self.width()

        if self.ufo_y > self.height():
            self.ufo_y = -self.ufo_label.height()
        elif self.ufo_y < -self.ufo_label.height():
            self.ufo_y = self.height()

        self.ufo_label.move(self.ufo_x, self.ufo_y)

    def keyPressEvent(self, event: QKeyEvent):
        if event.key() == Qt.Key.Key_Left:
            self.ufo_x -= self.move_step
        elif event.key() == Qt.Key.Key_Right:
            self.ufo_x += self.move_step
        elif event.key() == Qt.Key.Key_Up:
            self.ufo_y -= self.move_step
        elif event.key() == Qt.Key.Key_Down:
            self.ufo_y += self.move_step
        elif event.key() == Qt.Key.Key_Escape:
            self.close()
        else:
            return

        self.update_position()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = UFOController()
    window.show()
    sys.exit(app.exec())