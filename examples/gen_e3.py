# Схема электрическая принципиальная (Э3) — Тренажер реакции и памяти, лист А3.
# Условные графические обозначения по ГОСТ 2.728, 2.730, 2.741, 2.743, 2.755;
# шрифт ГОСТ 2.304 тип А (OpenGost Type A), текст контурами с наклоном 75°.
# Рамка и основная надпись — ГОСТ 2.104 (форма 1), как в структурной схеме.
import sys, os, math
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import Rectangle, PathPatch, Polygon, Arc
from matplotlib.textpath import TextPath
from matplotlib.transforms import Affine2D

_here = os.path.dirname(os.path.abspath(__file__))
_cands = ([sys.argv[2]] if len(sys.argv) > 2 else []) + [
    os.path.join(_here, '..', '..', 'opengostfont-ttf-0.3', 'OpenGostTypeA-Regular.ttf')]
FONT = next((p for p in _cands if os.path.exists(p)), None)
if FONT is None:
    sys.exit('Нет шрифта OpenGostTypeA-Regular.ttf')
fm.fontManager.addfont(FONT)
FP = fm.FontProperties(fname=FONT)
OUT = sys.argv[1] if len(sys.argv) > 1 else 'e3.pdf'

W, H = 420, 297                       # А3 альбомный
MM = 72 / 25.4
fig = plt.figure(figsize=(W / 25.4, H / 25.4))
ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, W); ax.set_ylim(0, H); ax.axis('off')

S, S2 = 0.5, 0.25                     # рамка: основная и тонкая
SU = 0.4                              # линии УГО
SW = 0.3                              # линии связи
SM = 0.7                              # контур основных элементов (микросхемы, модули)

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
SLANT = math.tan(math.radians(15))

def T(x, y, s, h=2.5, ha='center', rot=0, va='center'):
    em = h / CAP
    lines = s.split('\n'); n = len(lines); pitch = h * 1.75
    for i, line in enumerate(lines):
        if not line.strip():
            continue
        tp = TextPath((0, 0), line, size=em, prop=FP)
        w = tp.get_extents().x1
        dx = {'left': 0, 'center': -w / 2, 'right': -w}[ha]
        yb = ((n - 1) / 2 - i) * pitch - h / 2
        if va == 'bottom': yb += (n - 1) / 2 * pitch + h / 2
        tr = (Affine2D().skew(math.atan(SLANT), 0).translate(dx, yb)
              .rotate_deg(rot).translate(x, y))
        ax.add_patch(PathPatch(tr.transform_path(tp), fc='k', ec='none', lw=0))

def L(pts, w=SW):
    xs, ys = zip(*pts)
    ax.plot(xs, ys, color='k', lw=w * MM, solid_capstyle='butt', solid_joinstyle='miter')

def R(x0, y0, x1, y1, w=SU, fc='none'):
    ax.add_patch(Rectangle((min(x0, x1), min(y0, y1)), abs(x1 - x0), abs(y1 - y0),
                           fill=fc != 'none', fc=fc, lw=w * MM, ec='k'))

def ln(x1, y1, x2, y2, w=S):
    L([(x1, y1), (x2, y2)], w)

# ============================== Рамка А3 ===================================
FX0, FY0, FX1, FY1 = 20, 5, W - 5, H - 5
R(FX0, FY0, FX1, FY1, w=S)
# дополнительные графы слева (ГОСТ 2.104)
ys = [0, 25, 60, 85, 110, 145]
names = ['Инв. № подл.', 'Подп. и дата', 'Взам. инв. №', 'Инв. № дубл.', 'Подп. и дата']
for x in (8, 13): ln(x, FY0, x, FY0 + 145)
for y in ys: ln(8, FY0 + y, 20, FY0 + y)
for a, b, t in zip(ys, ys[1:], names): T(10.5, FY0 + (a + b) / 2, t, 2.5, rot=90)
for x in (8, 13): ln(x, FY1, x, FY1 - 120)
for y in (0, 60, 120): ln(8, FY1 - y, 20, FY1 - y)
T(10.5, FY1 - 30, 'Перв. примен.', 2.5, rot=90); T(10.5, FY1 - 90, 'Справ. №', 2.5, rot=90)
# графа обозначения документа, повернутая на 180°
R(FX0, FY1 - 14, FX0 + 70, FY1, w=S)
T(FX0 + 35, FY1 - 7, 'Тренажер реакции и памяти', 3.5, rot=180)
# основная надпись, форма 1
X0, Y0 = FX1, FY0
def sx(d): return X0 - d
def sy(d): return Y0 + d
R(sx(185), sy(0), sx(0), sy(55), w=S)
for dx in (168, 145, 130, 120): ln(sx(dx), sy(0), sx(dx), sy(55))
ln(sx(178), sy(30), sx(178), sy(55))
for i in range(1, 11):
    ln(sx(185), sy(5 * i), sx(120), sy(5 * i), S if i in (6, 7) else S2)
ln(sx(120), sy(40), sx(0), sy(40)); ln(sx(120), sy(15), sx(0), sy(15))
ln(sx(50), sy(0), sx(50), sy(40)); ln(sx(50), sy(35), sx(0), sy(35)); ln(sx(50), sy(20), sx(0), sy(20))
for dx in (45, 40): ln(sx(dx), sy(20), sx(dx), sy(35), S2)
ln(sx(35), sy(20), sx(35), sy(35)); ln(sx(18), sy(20), sx(18), sy(35)); ln(sx(30), sy(15), sx(30), sy(20))
T(sx(184), sy(32.5), 'Изм.', 2.5, ha='left')          # как «Разраб.», 1 мм от линии
for x, t in ((173, 'Лист'), (156.5, '№ докум.'), (137.5, 'Подп.'), (125, 'Дата')):
    T(sx(x), sy(32.5), t, 2.5)
for i, t in enumerate(('Разраб.', 'Провер.', 'Т.контр.', 'Реценз.', 'Н.контр.', 'Утверд.')):
    T(sx(184), sy(27.5 - 5 * i), t, 2.5, ha='left')
T(sx(167), sy(27.5), 'Иванов И. И.', 2.5, ha='left')
T(sx(167), sy(22.5), 'Петров П. П.', 2.5, ha='left')
T(sx(60), sy(47.5), 'Тренажер реакции и памяти', 5)
T(sx(85), sy(27.5), 'Схема электрическая\nпринципиальная', 3.5)
T(sx(42.5), sy(37.5), 'Лит.', 2.5); T(sx(26.5), sy(37.5), 'Масса', 2.5); T(sx(9), sy(37.5), 'Масшт.', 2.5)
T(sx(44), sy(17.5), 'Лист', 2.5); T(sx(35), sy(17.5), '1', 2.5)
T(sx(22), sy(17.5), 'Листов', 2.5); T(sx(8), sy(17.5), '1', 2.5)
T(sx(46), sy(7.5), 'МГТУ им. Н. Э. Баумана\nГруппа ИУ6-00Б', 3.5, ha='left')
T(sx(100), FY0 - 2.6, 'Копировал', 3.5)
T(sx(25), FY0 - 2.6, 'Формат А3', 3.5)

# ============================== Элементы схемы =============================
TR, TV, TP = 3.5, 2.5, 2.5            # позиционное обозначение, номинал, выводы/цепи

def dot(x, y):
    ax.add_patch(plt.Circle((x, y), 0.6, color='k'))

def wire(*pts):
    L(list(pts))

def lab(x, y, text, ha='left'):
    """Имя цепи над линией у точки (x, y)."""
    T(x, y + 1.9, text, TP, ha=ha)

def gnd(x, y):
    """Общий провод: вывод вниз от (x, y)."""
    L([(x, y), (x, y - 3)])
    for k, w in enumerate((5, 3.2, 1.4)):
        L([(x - w / 2, y - 3 - 1.1 * k), (x + w / 2, y - 3 - 1.1 * k)], SU)

def pwr(x, y, name='+5 В'):
    """Питание: вывод вверх от (x, y)."""
    L([(x, y), (x, y + 3)]); L([(x - 2.5, y + 3), (x + 2.5, y + 3)], SU)
    T(x, y + 5.2, name, TP)

def ends(cx, cy, o, half=7.5):
    return ((cx - half, cy), (cx + half, cy)) if o == 'h' else ((cx, cy + half), (cx, cy - half))

def _rot(cx, cy, o, pts):
    # pts заданы для горизонтали; для вертикали поворот на -90° (вывод 1 сверху)
    if o == 'h':
        return [(cx + x, cy + y) for x, y in pts]
    return [(cx - y, cy - x) for x, y in pts]

def _leads(cx, cy, o, a, half=7.5):
    L(_rot(cx, cy, o, [(-half, 0), (-a, 0)])); L(_rot(cx, cy, o, [(a, 0), (half, 0)]))

TOPLAB = False
def _refval(cx, cy, o, ref, val, dy=4.5):
    if TOPLAB and o == 'h':
        g, yb = (0.8, 5.6) if dy < 5 else (2.6, 4.8)      # у конденсатора — выше обкладок
        bl = cy + yb - TR / 2                                 # общая базовая линия
        T(cx - g, bl, ref, TR, ha='right', va='bottom'); T(cx + g, bl, val, TV, ha='left', va='bottom'); return
    if o == 'h':
        T(cx, cy + dy + 1.2, ref, TR); T(cx, cy - dy - 1.2, val, TV)
    else:
        xo = 4 if dy < 5 else 5                            # отступ от обкладок конденсатора
        T(cx + xo, cy + 2.2, ref, TR, ha='left'); T(cx + xo, cy - 2.6, val, TV, ha='left')

def resistor(cx, cy, o, ref, val):
    _leads(cx, cy, o, 5); p = _rot(cx, cy, o, [(-5, -2), (5, 2)])
    R(p[0][0], p[0][1], p[1][0], p[1][1]); _refval(cx, cy, o, ref, val); return ends(cx, cy, o)

def fuse(cx, cy, o, ref, val):
    resistor(cx, cy, o, ref, val); L(_rot(cx, cy, o, [(-5, 0), (5, 0)]), SU); return ends(cx, cy, o)

def capacitor(cx, cy, o, ref, val, polar=False):
    _leads(cx, cy, o, 0.8)
    L(_rot(cx, cy, o, [(-0.8, -3.5), (-0.8, 3.5)]), SU)
    if polar:
        p = _rot(cx, cy, o, [(0.8, -3.5), (1.8, 3.5)]); R(p[0][0], p[0][1], p[1][0], p[1][1])
        q = _rot(cx, cy, o, [(-2.6, 2.6)])[0]; T(q[0], q[1], '+', TP)
    else:
        L(_rot(cx, cy, o, [(0.8, -3.5), (0.8, 3.5)]), SU)
    _refval(cx, cy, o, ref, val, 5); return ends(cx, cy, o)

def crystal(cx, cy, o, ref, val):
    _leads(cx, cy, o, 2.6)
    for x in (-2.6, 2.6): L(_rot(cx, cy, o, [(x, -3), (x, 3)]), SU)
    p = _rot(cx, cy, o, [(-1.4, -3.5), (1.4, 3.5)]); R(p[0][0], p[0][1], p[1][0], p[1][1])
    _refval(cx, cy, o, ref, val, 5); return ends(cx, cy, o)

def led(cx, cy, o, ref, val):
    # анод — вывод 1 (слева/сверху), катод — вывод 2
    _leads(cx, cy, o, 2.5)
    ax.add_patch(Polygon(_rot(cx, cy, o, [(-2.5, 2.8), (-2.5, -2.8), (2.5, 0)]), closed=True,
                         fill=False, lw=SU * MM, ec='k'))
    L(_rot(cx, cy, o, [(2.5, -2.8), (2.5, 2.8)]), SU)
    for dx in (-0.6, 1.6):           # стрелки излучения
        a = _rot(cx, cy, o, [(dx, 3.2), (dx + 2.2, 6.0)]); L(a, SW)
        tip = a[1]; vx, vy = a[1][0] - a[0][0], a[1][1] - a[0][1]; n = math.hypot(vx, vy)
        vx, vy = vx / n, vy / n
        ax.add_patch(Polygon([tip, (tip[0] - 1.4 * vx + 0.5 * vy, tip[1] - 1.4 * vy - 0.5 * vx),
                              (tip[0] - 1.4 * vx - 0.5 * vy, tip[1] - 1.4 * vy + 0.5 * vx)],
                             closed=True, fc='k', ec='k', lw=0.1))
    _refval(cx, cy, o, ref, val, 6.5); return ends(cx, cy, o)

def button(cx, cy, o, ref, val):
    # кнопка нажимная с замыкающим контактом (ГОСТ 2.755)
    L(_rot(cx, cy, o, [(-7.5, 0), (-3, 0)])); L(_rot(cx, cy, o, [(3, 0), (7.5, 0)]))
    L(_rot(cx, cy, o, [(-3, 0), (3.4, 2.4)]), SU)
    L(_rot(cx, cy, o, [(0.4, 1.3), (0.4, 4.5)]), SW)
    L(_rot(cx, cy, o, [(-1.2, 4.5), (2.0, 4.5)]), SU)
    _refval(cx, cy, o, ref, val, 6.5); return ends(cx, cy, o)

def buzzer(cx, cy, o, ref, val):
    # прибор звуковой сигнализации: полуокружность на основании (ГОСТ 2.741)
    _leads(cx, cy, o, 3)
    c = _rot(cx, cy, o, [(0, 0)])[0]
    ang = 0 if o == 'h' else -90
    ax.add_patch(Arc(c, 8, 8, angle=ang, theta1=0, theta2=180, lw=SU * MM, ec='k'))
    L(_rot(cx, cy, o, [(-4, 0), (4, 0)]), SU)
    if o == 'h':                       # снизу у символа ничего нет — номинал ближе к линии
        T(cx, cy + 7.2, ref, TR); T(cx, cy - 3.6, val, TV)
    else:
        _refval(cx, cy, o, ref, val, 6)
    return ends(cx, cy, o)

def switch(cx, cy, o, ref, val):
    # выключатель однополюсный (ГОСТ 2.755)
    L(_rot(cx, cy, o, [(-7.5, 0), (-3, 0)])); L(_rot(cx, cy, o, [(3, 0), (7.5, 0)]))
    L(_rot(cx, cy, o, [(-3, 0), (3.4, 2.6)]), SU)
    _refval(cx, cy, o, ref, val, 6.5); return ends(cx, cy, o)

def inductor(cx, cy, o, ref, val):
    # дроссель (ГОСТ 2.723): четыре полуокружности
    _leads(cx, cy, o, 6)
    for k in range(4):
        c = _rot(cx, cy, o, [(-4.5 + 3 * k, 0)])[0]
        ax.add_patch(Arc(c, 3, 3, angle=0 if o == 'h' else -90, theta1=0, theta2=180, lw=SU * MM, ec='k'))
    _refval(cx, cy, o, ref, val, 4.5); return ends(cx, cy, o)

def schottky(cx, cy, o, ref, val):
    # диод Шоттки (ГОСТ 2.730): анод — вывод 1, катод — вывод 2
    _leads(cx, cy, o, 2.5)
    ax.add_patch(Polygon(_rot(cx, cy, o, [(-2.5, 2.8), (-2.5, -2.8), (2.5, 0)]), closed=True,
                         fill=False, lw=SU * MM, ec='k'))
    L(_rot(cx, cy, o, [(1.5, 2.8), (2.5, 2.8), (2.5, -2.8), (3.5, -2.8)]), SU)
    L(_rot(cx, cy, o, [(1.5, 2.8), (1.5, 2.0)]), SU); L(_rot(cx, cy, o, [(3.5, -2.8), (3.5, -2.0)]), SU)
    _refval(cx, cy, o, ref, val, 5); return ends(cx, cy, o)

def battery(cx, cy, ref, val):
    # батарея гальванических элементов (ГОСТ 2.768): два элемента, между ними штриховая линия;
    # длинная тонкая пластина — «+», короткая толстая — «−»; вертикально, «+» сверху
    L([(cx, cy + 10), (cx, cy + 4.5)]); L([(cx, cy - 4.5), (cx, cy - 10)])
    for yl, ys in ((cy + 4.5, cy + 3.0), (cy - 3.0, cy - 4.5)):
        L([(cx - 4.5, yl), (cx + 4.5, yl)], SU); L([(cx - 2.2, ys), (cx + 2.2, ys)], 1.0)
    ax.plot([cx, cx], [cy + 3.0, cy - 3.0], color='k', lw=SW * MM, ls=(0, (2, 1.5)))
    T(cx - 4.5, cy + 6.5, '+', TP)
    T(cx + 6, cy + 2.2, ref, TR, ha='left'); T(cx + 6, cy - 2.6, val, TV, ha='left')
    return (cx, cy + 10), (cx, cy - 10)

PITCH = 5.0
LEAD = 7.5
TAGL = 5.0                            # длина линии до стрелки адреса цепи

def tag(p, text, d='r', length=TAGL):
    """Адресная метка цепи: линия, зачерненная стрелка и имя цепи (как в образце)."""
    x, y = p
    vx, vy = {'r': (1, 0), 'l': (-1, 0), 'u': (0, 1), 'd': (0, -1)}[d]
    e = (x + vx * length, y + vy * length)
    b = (e[0] - vx * 3.0, e[1] - vy * 3.0)
    wire(p, b)
    ax.add_patch(Polygon([e, (b[0] - vy * 0.9, b[1] + vx * 0.9), (b[0] + vy * 0.9, b[1] - vx * 0.9)],
                         closed=True, fc='k', ec='k', lw=0.1))
    if d == 'r':   T(e[0] + 1.0, y, text, TP, ha='left')
    elif d == 'l': T(e[0] - 1.6, y, text, TP, ha='right')
    elif d == 'u': T(x, e[1] + 2.4, text, TP)
    else:          T(x, e[1] - 2.4, text, TP)
    return e

def ic(cx, ytop, ref, title, val, left, right, wl, wm, wr):
    """Микросхема по ГОСТ 2.743: основное поле и поля выводов; возвращает концы выводов."""
    n = max(len(left), len(right))
    hgt = (n + 1) * PITCH
    x0 = cx - wm / 2 - wl; x1 = cx + wm / 2 + wr
    R(x0, ytop - hgt, x1, ytop, w=SM)
    ln(cx - wm / 2, ytop - hgt, cx - wm / 2, ytop, SU); ln(cx + wm / 2, ytop - hgt, cx + wm / 2, ytop, SU)
    T(cx, ytop - 4.5 - (title.count('\n')) * 3.06, title, 3.5)
    T((x0 + x1) / 2, ytop + 9.6, ref, TR)          # как в образце: обозначение и тип над УГО
    T((x0 + x1) / 2, ytop + 3.8, val, TR)
    pins = {}
    for side, lst in (('l', left), ('r', right)):
        for i, p in enumerate(lst):
            if not p:
                continue
            num, name = p
            y = ytop - PITCH * (i + 1)
            if side == 'l':
                L([(x0, y), (x0 - LEAD, y)]); T(x0 - LEAD / 2, y + 1.6, num, TP)
                T(x0 + 1.4, y, name, TP, ha='left'); pins[num] = (x0 - LEAD, y)
            else:
                L([(x1, y), (x1 + LEAD, y)]); T(x1 + LEAD / 2, y + 1.6, num, TP)
                T(x1 - 2.0, y, name, TP, ha='right'); pins[num] = (x1 + LEAD, y)
    return pins

def table(x0, ytop, ref, title, head, widths, rows, side='l', stubs=True):
    """Таблица (как XP1/XP2 в образце): над ней обозначение и назначение, шапка, строки.
    Выводы — от первой графы (номер контакта): слева (side='l') или справа (side='r')."""
    n = len(rows); hgt = (n + 1) * PITCH; wsum = sum(widths)
    R(x0, ytop - hgt, x0 + wsum, ytop)
    xs_ = [x0]
    for w in widths: xs_.append(xs_[-1] + w)
    for x in xs_[1:-1]: ln(x, ytop - hgt, x, ytop, SU)
    ln(x0, ytop - PITCH, x0 + wsum, ytop - PITCH, SU)
    for j, h in enumerate(head): T((xs_[j] + xs_[j + 1]) / 2, ytop - PITCH / 2, h, TV)
    pins = {}
    for i, row in enumerate(rows):
        yc = ytop - PITCH * (i + 1.5)
        if i: ln(x0, ytop - PITCH * (i + 1), x0 + wsum, ytop - PITCH * (i + 1), SW)
        for j, c in enumerate(row): T((xs_[j] + xs_[j + 1]) / 2, yc, c, TP)
        if not stubs:
            continue
        if side == 'l':
            L([(x0, yc), (x0 - 2, yc)]); pins[row[0]] = (x0 - 2, yc)
        else:
            L([(x0 + wsum, yc), (x0 + wsum + 2, yc)]); pins[row[0]] = (x0 + wsum + 2, yc)
    T(x0, ytop + 1.85, ref, TR, ha='left', va='bottom'); T(x0 + 12, ytop + 1.85, title, TR, ha='left', va='bottom')
    return pins

VCC, GND = 'VCC', 'GND'
TL = 8                                 # длина линии до стрелки у таблиц

# ============================== Узел USB ===================================
xs1 = table(28, 262, 'XS1', 'USB', ('Конт.', 'Цепь'), (10, 13),
            [('1', '+5 В'), ('2', 'D−'), ('3', 'D+'), ('4', 'Земля'), ('5', 'Экран')], side='r')
p1 = xs1['1']
TOPLAB = True
f = fuse(64, p1[1], 'h', 'FU1', '0,5 А')
TOPLAB = False
wire(p1, f[0]); wire(f[1], (88, p1[1])); dot(80, p1[1])
capacitor(80, p1[1] - 7.5, 'v', 'C6', '0,1 мкФ'); tag((80, p1[1] - 15), GND, 'd', 6)
tag((88, p1[1]), 'VBUS', 'r')
tag(xs1['2'], 'UD−', 'r', 8); tag(xs1['3'], 'UD+', 'r', 8)
g4, g5 = xs1['4'], xs1['5']
wire(g4, (56, g4[1])); wire(g5, (56, g5[1])); wire((56, g4[1]), (56, g5[1])); dot(56, g5[1])
tag((56, g5[1]), GND, 'r', 5)

# преобразователь USB–UART: питается от USB (VBUS), в автономном режиме выключен
dd2 = ic(76, 208, 'DD2', 'USB/\nUART', 'CH340C',
         [('5', 'UD+'), ('6', 'UD−'), ('4', 'V3'), ('15', 'R232'), ('7', 'NC'), ('8', 'NC'), None, ('16', 'VCC'), ('1', 'GND')],
         [('2', 'TXD'), None, ('3', 'RXD'), None, ('13', 'DTR'), ('14', 'RTS'), ('9', 'CTS'), ('10', 'DSR'), ('11', 'RI'), ('12', 'DCD')],
         12, 16, 12)
tag(dd2['5'], 'UD+', 'l'); tag(dd2['6'], 'UD−', 'l')
tag(dd2['16'], 'VBUS', 'l'); tag(dd2['1'], GND, 'l')
v3 = dd2['4']; wire(v3, (29, v3[1]))
capacitor(29, v3[1] - 7.5, 'v', 'C7', '0,1 мкФ'); tag((29, v3[1] - 15), GND, 'd', 5)
TOPLAB = True
for n_, net, ref, kind in (('2', 'RXD', 'R3', 'r'), ('3', 'TXD', 'R4', 'r'), ('13', 'RESET', 'C8', 'c')):
    p = dd2[n_]; cx = p[0] + 10
    if kind == 'r':
        e = resistor(cx, p[1], 'h', ref, '1 кОм')
    else:
        e = capacitor(cx, p[1], 'h', '', '')
        T(cx, p[1] - 6.0, ref, TR); T(cx, p[1] - 10.2, '0,1 мкФ', TV)
    wire(p, e[0]); tag(e[1], net, 'r', 8)
TOPLAB = False

# кварцевый резонатор: C4 и C5 на общий провод одной линией
YQ = 138
bq = crystal(62, YQ, 'h', 'BQ1', '16 МГц')
wire((44, YQ), bq[0]); wire(bq[1], (80, YQ))
dot(44, YQ); dot(80, YQ)
capacitor(44, YQ - 7.5, 'v', 'C4', '22 пФ'); capacitor(80, YQ - 7.5, 'v', 'C5', '22 пФ')
wire((44, YQ - 15), (44, YQ - 19), (80, YQ - 19), (80, YQ - 15)); dot(62, YQ - 19)
tag((62, YQ - 19), GND, 'd', 9)
tag((44, YQ), 'XTAL1', 'l', 8); tag((80, YQ), 'XTAL2', 'r', 8)

# цепь питания: шины VCC и GND, развязка и индикатор (как в образце)
YV, YG = 100, 66
XB0, XB1 = 44, 104
tag((XB0, YV), VCC, 'l', 6); tag((XB0, YG), GND, 'l', 6)
wire((XB0, YV), (XB1, YV)); wire((XB0, YG), (XB1, YG))
# C2, C3 — у выводов питания DD1 (VCC, AVCC); общий фильтр шины — C9 на выходе DA1
for x, ref, val, pol in ((62, 'C2', '0,1 мкФ', False), (82, 'C3', '0,1 мкФ', False)):
    capacitor(x, (YV + YG) / 2, 'v', ref, val, polar=pol)
    wire((x, YV), (x, (YV + YG) / 2 + 7.5)); wire((x, YG), (x, (YV + YG) / 2 - 7.5))
    dot(x, YV); dot(x, YG)
r2 = resistor(XB1, YV - 7.5, 'v', 'R2', '1 кОм')
h1 = led(XB1, YG + 7.5, 'v', 'HL1', 'KP-2012SGC')
wire(r2[1], h1[0])
dot(94, YG); wire((94, YG), (94, YG - 1)); gnd(94, YG - 1)

# подключение питания микросхем и модулей (таблицей, ГОСТ 2.702)
px, py = 183 - 34, 104                 # таблица шириной 68 мм по оси DD1
T(px, py + 3.6, 'Подключение питания', TR, ha='left')
pw = table(px, py, '', '', ('Поз. обозн.', 'VCC', 'GND'), (24, 18, 26),
           [('DD1', '7, 20', '8, 22'), ('HG1', '2', '1')], stubs=False)

# ============================== Узел питания ===============================
# батарея GB1 (3 элемента AA) -> SA1 -> повышающий преобразователь DA1 MT3608 -> VCC 5 В
YIN = 110
gb = battery(254, YIN - 22, 'GB1', '3×AA, 4,5 В')
tag(gb[1], GND, 'd', 5)
sa = switch(265, YIN, 'h', 'SA1', '')
wire(gb[0], (254, YIN), sa[0])
da = ic(323, YIN + 5, 'DA1', 'DC/DC', 'MT3608',
        [('5', 'VIN'), ('4', 'EN'), None, ('2', 'GND')], [('1', 'SW'), None, None, ('3', 'FB')], 10, 16, 10)
wire(sa[1], da['5']); dot(282, YIN); dot(290, YIN)
wire(da['4'], (290, da['4'][1]), (290, YIN))                  # EN — к VIN (автозапуск)
capacitor(282, YIN - 7.5, 'v', '', ''); T(276.5, YIN - 5.3, 'C1', TR, ha='right'); T(276.5, YIN - 10, '22 мкФ', TV, ha='right')
tag((282, YIN - 15), GND, 'd', 5)
wire(da['2'], (293, da['2'][1])); tag((293, da['2'][1]), GND, 'd', 5)
# дроссель от VIN к SW
wire((282, YIN), (282, YIN + 25))
TOPLAB = True
l1 = inductor(323, YIN + 25, 'h', 'L1', '4,7 мкГн')
TOPLAB = False
wire((282, YIN + 25), l1[0]); wire(l1[1], (354, YIN + 25), (354, YIN)); dot(354, YIN)
wire(da['1'], (354, YIN))
vd = schottky(361.5, YIN, 'h', '', '')
T(361.5, YIN + 5.75, 'VD1', TR, va='bottom'); T(366.5, YIN + 5.75, 'SS14', TV, ha='left', va='bottom')
wire(vd[1], (398, YIN)); dot(376, YIN); dot(390, YIN)
resistor(376, YIN - 7.5, 'v', '', ''); T(372, YIN - 5.3, 'R9', TR, ha='right'); T(372, YIN - 10, '110 кОм', TV, ha='right')
wire(da['3'], (376, da['3'][1])); dot(376, da['3'][1])
r10 = resistor(376, da['3'][1] - 7.5, 'v', '', ''); T(372, da['3'][1] - 5.3, 'R10', TR, ha='right')
T(372, da['3'][1] - 10, '15 кОм', TV, ha='right'); tag(r10[1], GND, 'd', 5)
capacitor(390, YIN - 7.5, 'v', 'C9', '22 мкФ'); tag((390, YIN - 15), GND, 'd', 5)
tag((398, YIN), VCC, 'r')

# ============================== Микроконтроллер ============================
# выводы питания 7, 20 (VCC) и 8, 22 (GND) — в таблице питания
dd1 = ic(180, 266, 'DD1', 'MCU', 'ATmega168PA-PU',
         [('1', 'RESET'), ('9', 'XTAL1'), ('10', 'XTAL2'), None, ('21', 'AREF')],
         [('2', 'PD0/RXD'), ('3', 'PD1/TXD'), ('4', 'PD2/INT0'), ('5', 'PD3/INT1'), ('6', 'PD4'), ('11', 'PD5'),
          ('12', 'PD6'), ('13', 'PD7'), None, ('14', 'PB0'), ('15', 'PB1'), ('16', 'PB2'), ('17', 'PB3/MOSI'),
          ('18', 'PB4/MISO'), ('19', 'PB5/SCK'), None, ('23', 'PC0'), ('24', 'PC1'), ('25', 'PC2'), ('26', 'PC3'),
          ('27', 'PC4'), ('28', 'PC5')],
         16, 14, 22)
rs = dd1['1']; nx = rs[0] - 9
wire(rs, (nx, rs[1])); dot(nx, rs[1])
r1 = resistor(nx, rs[1] + 9.5, 'v', 'R1', '10 кОм'); wire(r1[1], (nx, rs[1])); tag(r1[0], VCC, 'u', 4)
jx = nx - 10
wire((nx, rs[1]), (jx, rs[1])); dot(jx, rs[1]); tag((jx, rs[1]), 'RESET', 'u', 7)
sb = button(jx - 13, rs[1], 'h', 'SB1', 'TL3342')
wire(sb[1], (jx, rs[1])); tag(sb[0], GND, 'l')
tag(dd1['9'], 'XTAL1', 'l'); tag(dd1['10'], 'XTAL2', 'l')

# сигналы по назначению
SIG = {'2': 'RXD', '3': 'TXD', '4': 'BTN1', '5': 'BTN2', '6': 'BTN3', '11': 'BTN4', '12': 'RS', '13': 'E',
       '14': 'DB4', '15': 'DB5', '16': 'DB6', '17': 'DB7', '18': 'SND',
       '23': 'LED1', '24': 'LED2', '25': 'LED3', '26': 'LED4'}
for num, net in SIG.items():
    tag(dd1[num], net, 'r')

# излучатель
ha = buzzer(183, 124, 'h', 'HA1', 'ЗП-3')   # по оси DD1 (центр контура 183)
tag(ha[0], 'SND', 'l'); tag(ha[1], GND, 'r')

# ============================== ЖКИ ========================================
# выводы питания логики 2 (VCC) и 1 (GND) — в таблице питания; подсветка 15/16 — на схеме
hg = ic(282, 276, 'HG1', 'HG', 'MT-16S2H',
        [('4', 'RS'), ('6', 'E'), None, ('11', 'DB4'), ('12', 'DB5'), ('13', 'DB6'), ('14', 'DB7'), None,
         ('7', 'DB0'), ('8', 'DB1'), ('9', 'DB2'), ('10', 'DB3'), None, ('3', 'V0'), ('5', 'R/W'), ('16', 'K'), None,
         ('15', 'A')],
        [], 12, 16, 0)
for num, t in (('4', 'RS'), ('6', 'E'), ('11', 'DB4'), ('12', 'DB5'), ('13', 'DB6'), ('14', 'DB7')):
    tag(hg[num], t, 'l')
v0, rw = hg['3'], hg['5']; gx = v0[0] - 5
kk = hg['16']
for p in (v0, rw, kk): wire(p, (gx, p[1]))
wire((gx, v0[1]), (gx, kk[1])); dot(gx, rw[1]); dot(gx, kk[1])
tag((gx, kk[1]), GND, 'l', 6)
aa = hg['15']; r11 = resistor(aa[0] - 10, aa[1], 'h', 'R11', '33 Ом')   # ограничение тока подсветки
wire(aa, r11[1]); tag(r11[0], VCC, 'l')

# ============================== Кнопки со светодиодами =====================
# кнопки замыкают вход на общий провод (подтяжка — внутренняя, INPUT_PULLUP);
# светодиоды подсветки — через токоограничивающие резисторы
XL, XG = 323, 388
ytop_b = 272
for k in range(4):
    yb = ytop_b - 34 * k; yl = yb - 14
    tag((XL, yb), 'BTN%d' % (k + 1), 'l')
    sb_ = button(338, yb, 'h', 'SB%d' % (k + 2), '')
    wire((XL, yb), sb_[0]); wire(sb_[1], (XG, yb))
    if k > 0: dot(XG, yb)                          # верхняя ветка — поворот шины, без точки
    tag((XL, yl), 'LED%d' % (k + 1), 'l')
    r_ = resistor(336, yl, 'h', 'R%d' % (k + 5), '330 Ом')
    h_ = led(360, yl, 'h', '', ''); T(360, yl - 5.5, 'HL%d' % (k + 2), TR)
    wire((XL, yl), r_[0]); wire(r_[1], h_[0]); wire(h_[1], (XG, yl))
    dot(XG, yl)                                    # нижняя ветка — Т-узел со стрелкой GND
ybot = ytop_b - 34 * 3 - 14
wire((XG, ytop_b), (XG, ybot)); tag((XG, ybot), GND, 'd', 9)

# примечание
T(sx(185), sy(55) + 4, 'Примечание — Основные элементы схемы DD1, DD2, DA1, HG1 выделены утолщенной линией.', TV, ha='left')

fig.savefig(OUT)
print('ok', OUT)
