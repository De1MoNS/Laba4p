import sys
import random
from PyQt6 import QtWidgets, uic
from PyQt6.QtCore import Qt

# 4 Задание
class MainWindow(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi("Escape.ui", self)

        self.setFixedSize(600, 400)

        # Получаем ссылку на кнопку
        self.escape_button = self.findChild(QtWidgets.QPushButton, "escapeButton")

        self.escape_button.setFixedSize(120, 40)

        # Включаем отслеживание событий мыши для кнопки
        self.escape_button.setMouseTracking(True)
        self.centralWidget().setMouseTracking(True)

    def eventFilter(self, obj, event):
        # Обработчик событий для отслеживания позиции мыши
        if obj == self.escape_button and event.type() == event.Type.MouseMove:
            self.check_cursor_distance(event.globalPosition().toPoint())
        return super().eventFilter(obj, event)

    def check_cursor_distance(self, cursor_pos):
        button_global_pos = self.escape_button.mapToGlobal(self.escape_button.rect().center())

        distance = ((cursor_pos.x() - button_global_pos.x()) ** 2 +
                    (cursor_pos.y() - button_global_pos.y()) ** 2) ** 0.5

        # Перемещаем кнопку при приближении курсора
        if distance < 80:
            self.move_button()

    def move_button(self):
        window_width = self.width()
        window_height = self.height()
        button_width = self.escape_button.width()
        button_height = self.escape_button.height()

        # Cлучайные координаты
        new_x = random.randint(10, window_width - button_width - 10)
        new_y = random.randint(10, window_height - button_height - 10)

        self.escape_button.move(new_x, new_y)


if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    window = MainWindow()

    # Обработчик событий для кнопки
    window.escape_button.installEventFilter(window)

    window.show()
    sys.exit(app.exec())