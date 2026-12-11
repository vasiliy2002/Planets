import datetime as dt
import math
from skyfield.api import load

ts = load.timescale()

# Конфигурационный файл

# Стартовые размеры окна [пиксели]
WINDOW_WIDTH = 1600
WINDOW_HEIGHT = 1000

# Ширина орбит [пиксели]
ORBIT_LINEWIDTH = 1

MASS_CENTER_SIZE = 12

# Размер планет
PLANET_SIZE = 12

# Стартовый масштаб
SCALE = 1e-6

MIN_SCALE, MAX_SCALE = 1e-09, 1e-05

MASS_CENTER_LINEWIDTH = 1

# Стартовая частота отрисовки
FPS = 60

# Количество земных дней проходящих за секунду использования программы
TIME_SEC = dt.timedelta(days=90)

# Частота обновления надписи с текущим временем в секунду
DATE_LABEL_REFRESH_RATE = 2

START_DATE = ts.utc(2000, 1, 1, 12, 0) #dt.datetime(2000, 1, 1, 12, 0)
ROOT_DATE = ts.tt(2000, 1, 1, 12, 0)

# Мультипликатор масштаба при управлении колесиком
SCROLL_SCALE_VALUE = 1.2

# Стартовые положения планет на орбитах [радианы]
START_POS = [
	(252.4046828 * math.pi / 180), # Меркурий
	(181.7880927 * math.pi / 180), # Венера
	(99.8647836 * math.pi / 180), # Земля
	(359.1297054 * math.pi / 180), # Марс
	(36.2464785 * math.pi / 180), # Юпитер
	(45.7022703 * math.pi / 180), # Сатурн
	(316.411957 * math.pi / 180), # Уран
	(303.9248499 * math.pi / 180), # Нептун
	#(250.5450920 * math.pi / 180) # Плутон
]

PLANET_COLORS = [
	[0.65, 0.65, 0.68, 1.0],
	[0.9, 0.75, 0.5, 1.0],
	[0.2, 0.55, 0.9, 1.0],
	[0.85, 0.3, 0.2, 1.0],
	[0.85, 0.45, 0.2, 1.0],
	[0.95, 0.88, 0.55, 1.0],
	[0.55, 0.85, 0.8, 1.0],
	[0.25, 0.4, 0.85, 1.0]
]

RU2ENG = {
	'Цветовая тема:': 'Color scheme',
	'Центр координат:': 'Coordinate center',
	'Центр масс': 'Planets Barycenter',
	'Солнце': 'Sun',
	'Меркурий': 'Mercury',
	'Венера': 'Venus',
	'Земля': 'Earth',
	'Марс': 'Mars',
	'Юпитер': 'Jupiter',
	'Сатурн': 'Saturn',
	'Уран': 'Uranus',
	'Нептун': 'Neptune',
	'Время учета позиций': 'Position recording time',
	'Внутренних планет:': 'Inner planets:',
	'Внешних планет:': 'Outer planets:',
	'Луна': 'Moon',
	'Подписи небесных тел:': 'Labels of celestial bodies:',
	'Красная точка:': 'Red dot:',
	'Таблица расстояний:': 'Distance table:',
	'Графики:': 'Plots:',
	'Масштаб Луны:': 'Scale of the Moon:',
	'Скорость:': 'Speed:',
	'Ввод даты в формате: B.C./A.D. год-номер месяца-номер дня': 'nter the date in the format: B.C./A.D. year-month number-day number',
	'Установить дату:': 'Set date:',
	'Объект': 'Object',
	'Градус': 'Degree',
	'Расстояние от Земли (км)': 'Distance from Earth (km)',
	'Диапозон времени:': 'Time span:',
	'Мин. y:': '',
	'Диапозон y:': '',
	'Если кликнуть мышью внутри графика, то тут появятся значения координат.': 'If you click inside the graph, the coordinate values ​​will appear there.'
}
