# Схема электрическая структурная (Э1) — Тренажер реакции и памяти.
# Лист А4 альбомный, оформление по образцу кафедры: дополнительные графы
# вдоль верхнего края, перевёрнутая графа обозначения, основная надпись
# по ГОСТ 2.104 (форма 1), «Копировал» и «Формат А4» под рамкой.
import sys, os, math
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import Rectangle, PathPatch
from matplotlib.textpath import TextPath
from matplotlib.transforms import Affine2D

# Шрифт ГОСТ 2.304 тип А (OpenGost Type A): 2-й аргумент или папка курсовой
_here = os.path.dirname(os.path.abspath(__file__))
_cands = ([sys.argv[2]] if len(sys.argv) > 2 else []) + [
    os.path.join(_here, '..', '..', 'opengostfont-ttf-0.3', 'OpenGostTypeA-Regular.ttf')]
FONT = next((p for p in _cands if os.path.exists(p)), None)
if FONT is None:
    sys.exit('Нет шрифта OpenGostTypeA-Regular.ttf')
fm.fontManager.addfont(FONT)
FP = fm.FontProperties(fname=FONT)
OUT = sys.argv[1] if len(sys.argv) > 1 else 'e1.pdf'

W, H = 297, 210                       # А4 альбомный
MM = 72 / 25.4
fig = plt.figure(figsize=(W / 25.4, H / 25.4))
ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, W); ax.set_ylim(0, H); ax.axis('off')

S, S2, SL = 0.5, 0.25, 0.25           # основная, тонкая, линии связи (мм)

def _cap_ratio(path):
    try:
        from fontTools.ttLib import TTFont
        from fontTools.pens.boundsPen import BoundsPen
        f = TTFont(path); gs = f.getGlyphSet(); p = BoundsPen(gs)
        gs[f.getBestCmap()[ord('H')]].draw(p)
        return (p.bounds[3] - p.bounds[1]) / f['head'].unitsPerEm
    except Exception:
        return 0.72
CAP = _cap_ratio(FONT)
SLANT = math.tan(math.radians(15))    # наклон 75° (ГОСТ 2.304)

def T(x, y, s, h=3.5, ha='center', rot=0):
    """Текст контурами шрифта; h — высота прописных, мм; (x, y) — центр строки/блока."""
    em = h / CAP
    lines = s.split('\n'); n = len(lines); pitch = h * 1.75
    for i, line in enumerate(lines):
        if not line.strip():
            continue
        tp = TextPath((0, 0), line, size=em, prop=FP)
        w = tp.get_extents().x1
        dx = {'left': 0, 'center': -w / 2, 'right': -w}[ha]
        yb = ((n - 1) / 2 - i) * pitch - h / 2
        tr = (Affine2D().skew(math.atan(SLANT), 0).translate(dx, yb)
              .rotate_deg(rot).translate(x, y))
        ax.add_patch(PathPatch(tr.transform_path(tp), fc='k', ec='none', lw=0))

def L(pts, w=SL):
    xs, ys = zip(*pts)
    ax.plot(xs, ys, color='k', lw=w * MM, solid_capstyle='butt', solid_joinstyle='miter')

def R(x0, y0, x1, y1, w=S):
    ax.add_patch(Rectangle((x0, y0), x1 - x0, y1 - y0, fill=False, lw=w * MM, ec='k'))

def ln(x1, y1, x2, y2, w=S):
    L([(x1, y1), (x2, y2)], w)

# ============================== Рамка ======================================
FX0, FY0, FX1, FY1 = 5, 5, W - 5, H - 20          # поле подшивки — сверху
R(FX0, FY0, FX1, FY1)

# Дополнительные графы вдоль верхнего края (над рамкой)
def top_cells(x0, cells):
    x = x0
    for wdt, txt in cells:
        R(x, FY1, x + wdt, FY1 + 12)
        ln(x, FY1 + 7, x + wdt, FY1 + 7)
        T(x + wdt / 2, FY1 + 9.5, txt, 3)
        x += wdt
top_cells(FX0, [(25, 'Инв. № подл.'), (35, 'Подп. и дата'), (25, 'Взам. инв. №'),
                (25, 'Инв. № дубл.'), (35, 'Подп. и дата')])
top_cells(FX1 - 120, [(60, 'Справ. №'), (60, 'Перв. примен.')])

# Графа обозначения документа, повёрнутая на 180°
R(FX0, FY1 - 14, FX0 + 70, FY1)
T(FX0 + 35, FY1 - 7, 'Тренажер реакции и памяти', 3.5, rot=180)

# Основная надпись, форма 1 (185×55)
X0, Y0 = FX1, FY0
def sx(d): return X0 - d
def sy(d): return Y0 + d
R(sx(185), sy(0), sx(0), sy(55))
for dx in (168, 145, 130, 120):
    ln(sx(dx), sy(0), sx(dx), sy(55))
ln(sx(178), sy(30), sx(178), sy(55))               # графа «Изм.» — только в верхней части
for i in range(1, 11):
    ln(sx(185), sy(5 * i), sx(120), sy(5 * i), S if i in (6, 7) else S2)
ln(sx(120), sy(40), sx(0), sy(40)); ln(sx(120), sy(15), sx(0), sy(15))
ln(sx(50), sy(0), sx(50), sy(40)); ln(sx(50), sy(35), sx(0), sy(35)); ln(sx(50), sy(20), sx(0), sy(20))
for dx in (45, 40): ln(sx(dx), sy(20), sx(dx), sy(35), S2)
ln(sx(35), sy(20), sx(35), sy(35)); ln(sx(18), sy(20), sx(18), sy(35)); ln(sx(30), sy(15), sx(30), sy(20))
T(sx(184), sy(32.5), 'Изм.', 2.5, ha='left')          # как «Разраб.», 1 мм от линии
for x, t in ((173, 'Лист'), (156.5, '№ докум.'), (137.5, 'Подп.'), (125, 'Дата')):
    T(sx(x), sy(32.5), t, 2.5)
names = ('Разраб.', 'Провер.', 'Т.контр.', 'Реценз.', 'Н.контр.', 'Утверд.')
for i, t in enumerate(names):
    T(sx(184), sy(27.5 - 5 * i), t, 2.5, ha='left')
T(sx(167), sy(27.5), 'Иванов И. И.', 2.5, ha='left')
T(sx(167), sy(22.5), 'Петров П. П.', 2.5, ha='left')
T(sx(60), sy(47.5), 'Тренажер реакции и памяти', 5)
T(sx(118), sy(27.5), 'Схема электрическая структурная', 3.5, ha='left')
T(sx(42.5), sy(37.5), 'Лит.', 2.5); T(sx(26.5), sy(37.5), 'Масса', 2.5); T(sx(9), sy(37.5), 'Масшт.', 2.5)
T(sx(44), sy(17.5), 'Лист', 2.5); T(sx(35), sy(17.5), '1', 2.5)
T(sx(22), sy(17.5), 'Листов', 2.5); T(sx(8), sy(17.5), '1', 2.5)
T(sx(46), sy(7.5), 'МГТУ им. Н. Э. Баумана\nГруппа ИУ6-00Б', 3, ha='left')
T(sx(100), FY0 - 2.6, 'Копировал', 3.5)
T(sx(25), FY0 - 2.6, 'Формат А4', 3.5)

# ============================== Схема ======================================
TB = 3.5            # надписи в блоках
TS = 3.0            # подписи связей

def box(x0, y0, x1, y1, text):
    R(x0, y0, x1, y1)
    T((x0 + x1) / 2, (y0 + y1) / 2, text, TB)

def arrow(x, y, d, l=3.0, b=0.9):
    # открытая стрелка (две короткие линии), остриё в (x, y)
    vx, vy = {'r': (1, 0), 'l': (-1, 0), 'u': (0, 1), 'd': (0, -1)}[d]
    bx, by = x - vx * l, y - vy * l
    nx, ny = -vy * b, vx * b
    L([(bx + nx, by + ny), (x, y), (bx - nx, by - ny)])

def link(pts, label=None, at=None, ha='center', end=True):
    L(pts)
    if end:
        a, b = pts[-2], pts[-1]
        d = 'r' if b[0] > a[0] else 'l' if b[0] < a[0] else 'u' if b[1] > a[1] else 'd'
        arrow(*b, d)
    if label:
        T(at[0], at[1], label, TS, ha=ha)

def dot(x, y):
    ax.add_patch(plt.Circle((x, y), 0.6, color='k'))

# Блоки
box(50, 140, 85, 157, 'Интерфейс USB')
box(50, 103, 78, 118, 'Кнопка сброса')
box(50, 80, 85, 96, 'Кварцевый\nрезонатор')
MX0, MX1, MY0, MY1 = 125, 165, 85, 157
box(MX0, MY0, MX1, MY1, 'Микроконтроллер')
box(205, 140, 250, 157, 'Кнопки со встроенными\nсветодиодами')
box(205, 111, 250, 128, 'ЖКИ')
box(205, 85, 250, 102, 'Звуковой излучатель')

# Связь с компьютером
link([(14, 148.5), (50, 148.5)], 'Компьютер (USB)', (31, 151.5))

# Интерфейс USB <-> микроконтроллер
link([(85, 148.5), (MX0, 148.5)], 'Прошивка', (105, 151.5))

# Сброс: кнопка и автосброс от интерфейса USB
link([(78, 110.5), (MX0, 110.5)], 'Сброс', (105, 113.5))
link([(85, 88), (MX0, 88)], 'Тактовый сигнал', (105, 91))
link([(70, 140), (70, 126), (MX0, 126)], 'Автосброс', (100, 129))   # отдельная линия в МК

# Микроконтроллер -> периферия
link([(205, 152), (MX1, 152)], 'Нажатия кнопок', (185, 155))
link([(MX1, 145), (205, 145)], 'Подсветка кнопок', (185, 148))
link([(MX1, 119.5), (205, 119.5)], 'Команды и символы', (185, 122.5))
link([(MX1, 93.5), (205, 93.5)], 'Звуковой сигнал', (185, 96.5))

# Питание +5 В от интерфейса USB
L([(50, 143), (40, 143), (40, 72), (262, 72), (262, 148.5)])
link([(145, 72), (145, MY0)])
dot(145, 72)
link([(262, 148.5), (250, 148.5)])
link([(262, 119.5), (250, 119.5)])
dot(262, 119.5)
T(100, 74.8, 'Питание +5 В', TS)

fig.savefig(OUT)
print('ok', OUT)
