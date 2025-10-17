import sys
import random
from PyQt6.QtWidgets import QApplication, QMainWindow
from PyQt6.QtGui import QPainter, QColor, QPolygon
from PyQt6.QtCore import Qt, QPoint
from PyQt6.uic import loadUiType

# 3 Задание
Ui_MainWindow, _ = loadUiType('Draw.ui')

class MainWindow(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.shapes = []

        self.drawingWidget.mousePressEvent = self.mouse_press
        self.drawingWidget.keyPressEvent = self.key_press
        self.drawingWidget.paintEvent = self.paint_event

        # Устанавливаем фокус на виджет рисования
        self.drawingWidget.setFocus()

    def add_shape(self, shape_type, position):
        size = random.randint(30, 80)
        color = QColor(
            random.randint(0, 255),
            random.randint(0, 255),
            random.randint(0, 255)
        )

        self.shapes.append({
            'type': shape_type,
            'position': position,
            'size': size,
            'color': color
        })
        self.drawingWidget.update()

    def paint_event(self, event):
        painter = QPainter(self.drawingWidget)
        # Включение сглаживания
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)

        for shape in self.shapes:
            painter.setBrush(shape['color'])
            painter.setPen(QColor(0, 0, 0))  # Черная обводка

            x = shape['position'].x() - shape['size'] // 2
            y = shape['position'].y() - shape['size'] // 2

            if shape['type'] == 'circle':
                painter.drawEllipse(x, y, shape['size'], shape['size'])
            elif shape['type'] == 'square':
                painter.drawRect(x, y, shape['size'], shape['size'])
            elif shape['type'] == 'triangle':
                half_size = shape['size'] // 2
                points = [
                    QPoint(shape['position'].x(), shape['position'].y() - half_size),
                    QPoint(shape['position'].x() - half_size, shape['position'].y() + half_size),
                    QPoint(shape['position'].x() + half_size, shape['position'].y() + half_size)
                ]
                painter.drawPolygon(QPolygon(points))

        painter.end()

    def mouse_press(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            self.add_shape('circle', event.pos())
        elif event.button() == Qt.MouseButton.RightButton:
            self.add_shape('square', event.pos())

    def key_press(self, event):
        if event.key() == Qt.Key.Key_Space:
            cursor_pos = self.drawingWidget.mapFromGlobal(self.drawingWidget.cursor().pos())
            self.add_shape('triangle', cursor_pos)
        else:
            super().keyPressEvent(event)


def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())


if __name__ == '__main__':
    main()