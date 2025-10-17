import sys
import csv
from PyQt6 import QtWidgets, uic
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QColor

# 1 Задание
class OlympiadResults(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi('Olympiad.ui', self)  # Загружаем UI файл

        self.data = []
        self.load_data()

        self.setup_ui()

        # Подключение сигналов
        self.school_combo.currentTextChanged.connect(self.apply_filters)
        self.class_combo.currentTextChanged.connect(self.apply_filters)

    def load_data(self):
        try:
            with open('rez.csv', 'r', encoding='utf-8') as file:
                csv_reader = csv.reader(file)
                headers = next(csv_reader)  # Пропускаем заголовок

                for row in csv_reader:
                    if len(row) >= 8:
                        login = row[2]
                        school = ""
                        class_num = ""

                        if login.startswith('sh-kaluga16-'):
                            parts = login.split('-')
                            if len(parts) >= 4:
                                school = parts[2]
                                class_num = parts[3]

                        # Добавляем данные
                        self.data.append({
                            'place': row[0],
                            'user_name': row[1],
                            'login': login,
                            'task1': row[3],
                            'task2': row[4],
                            'task3': row[5],
                            'task4': row[6],
                            'score': int(row[7]) if row[7] else 0,
                            'school': school,
                            'class': class_num
                        })
        except FileNotFoundError:
            print("Файл rez.csv не найден")
        except Exception as e:
            print(f"Ошибка при чтении файла: {e}")

    def setup_ui(self):
        # Получаем уникальные школы и классы
        schools = set()
        classes = set()

        for item in self.data:
            if item['school']:
                schools.add(item['school'])
            if item['class']:
                classes.add(item['class'])

        # Заполнение выпадающих списков
        self.school_combo.addItem("Все школы")
        self.class_combo.addItem("Все классы")

        for school in sorted(schools):
            self.school_combo.addItem(school)

        for class_num in sorted(classes):
            self.class_combo.addItem(class_num)

        # Настройка таблицы
        self.table_widget.setColumnCount(3)
        self.table_widget.setHorizontalHeaderLabels(["Логин", "ФИО", "Баллы"])
        self.table_widget.horizontalHeader().setStretchLastSection(True)

        # Первоначальное отображение данных
        self.apply_filters()

    def apply_filters(self):
        # Применение фильтров
        school_filter = self.school_combo.currentText()
        class_filter = self.class_combo.currentText()

        filtered_data = []

        for item in self.data:
            school_match = (school_filter == "Все школы" or item['school'] == school_filter)
            class_match = (class_filter == "Все классы" or item['class'] == class_filter)

            if school_match and class_match:
                filtered_data.append(item)

        # Отображение отфильтрованных данных
        self.display_data(filtered_data)

    def display_data(self, data):
        # Очистка таблицы
        self.table_widget.setRowCount(0)

        if not data:
            return

        # Сортировка по баллам (по убыванию)
        sorted_data = sorted(data, key=lambda x: x['score'], reverse=True)

        # Определение мест
        current_score = None
        current_place = 0
        place_counter = 0

        for item in sorted_data:
            place_counter += 1
            if item['score'] != current_score:
                current_place = place_counter
                current_score = item['score']
            item['calculated_place'] = current_place

        # Отображение данных в таблице
        for i, item in enumerate(sorted_data):
            self.table_widget.insertRow(i)

            # Заполнение данных
            self.table_widget.setItem(i, 0, QtWidgets.QTableWidgetItem(item['login']))
            self.table_widget.setItem(i, 1, QtWidgets.QTableWidgetItem(item['user_name']))
            self.table_widget.setItem(i, 2, QtWidgets.QTableWidgetItem(str(item['score'])))

            # Подсветка призеров
            place = item['calculated_place']
            if place == 1:
                self.highlight_row(i, QColor(255, 215, 0))  # Золотой
            elif place == 2:
                self.highlight_row(i, QColor(192, 192, 192))  # Серебряный
            elif place == 3:
                self.highlight_row(i, QColor(205, 127, 50))  # Бронзовый

    def highlight_row(self, row, color):
        for col in range(self.table_widget.columnCount()):
            item = self.table_widget.item(row, col)
            if item:
                item.setBackground(color)


if __name__ == '__main__':
    app = QtWidgets.QApplication(sys.argv)
    window = OlympiadResults()
    window.show()
    sys.exit(app.exec())