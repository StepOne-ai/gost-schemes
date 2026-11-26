# Схема электрическая структурная (Э1, по сути функциональная: внутренняя структура МК
# по документации ATmega168PA, подробно — блоки, с которыми МК обменивается,
# и цепи питания) — Тренажер реакции и памяти, лист А3.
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
OUT = sys.argv[1] if len(sys.argv) > 1 else 'e1.pdf'

W, H = 420, 297                       # А3 альбомный
MM = 72 / 25.4
fig = plt.figure(figsize=(W / 25.4, H / 25.4))
ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, W); ax.set_ylim(0, H); ax.axis('off')

S, S2 = 0.5, 0.25                     # рамка: основная и тонкая
SU = 0.4                              # линии УГО
SW = 0.3                              # линии связи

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
T(sx(85), sy(27.5), 'Схема электрическая\nструктурная', 3.5)
T(sx(42.5), sy(37.5), 'Лит.', 2.5); T(sx(26.5), sy(37.5), 'Масса', 2.5); T(sx(9), sy(37.5), 'Масшт.', 2.5)
T(sx(44), sy(17.5), 'Лист', 2.5); T(sx(35), sy(17.5), '1', 2.5)
T(sx(22), sy(17.5), 'Листов', 2.5); T(sx(8), sy(17.5), '1', 2.5)
T(sx(46), sy(7.5), 'МГТУ им. Н. Э. Баумана\nГруппа ИУ6-00Б', 3, ha='left')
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
        g = 0.8 if dy < 5 else 2.0
        T(cx - g, cy + 4.6, ref, TR, ha='right'); T(cx + g, cy + 4.2, val, TV, ha='left'); return
    if o == 'h':
        T(cx, cy + dy + 1.2, ref, TR); T(cx, cy - dy - 1.2, val, TV)
    else:
        T(cx + 4, cy + 2.2, ref, TR, ha='left'); T(cx + 4, cy - 2.6, val, TV, ha='left')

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
    _refval(cx, cy, o, ref, val, 6); return ends(cx, cy, o)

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
    elif d == 'l': T(e[0] - 1.0, y, text, TP, ha='right')
    elif d == 'u': T(x, e[1] + 2.4, text, TP)
    else:          T(x, e[1] - 2.4, text, TP)
    return e

def ic(cx, ytop, ref, title, val, left, right, wl, wm, wr):
    """Микросхема по ГОСТ 2.743: основное поле и поля выводов; возвращает концы выводов."""
    n = max(len(left), len(right))
    hgt = (n + 1) * PITCH
    x0 = cx - wm / 2 - wl; x1 = cx + wm / 2 + wr
    R(x0, ytop - hgt, x1, ytop)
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
                T(x0 + 1.2, y, name, TP, ha='left'); pins[num] = (x0 - LEAD, y)
            else:
                L([(x1, y), (x1 + LEAD, y)]); T(x1 + LEAD / 2, y + 1.6, num, TP)
                T(x1 - 1.2, y, name, TP, ha='right'); pins[num] = (x1 + LEAD, y)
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
    T(x0, ytop + 3.6, ref, TR, ha='left'); T(x0 + 12, ytop + 3.4, title, TV, ha='left')
    return pins


from matplotlib.patches import Rectangle as _Rect
TB = 2.5                               # надписи в блоках
USED, FREE = 0.7, 0.25                 # толщина рамки: задействованный / незадействованный блок

def blk(x0, y0, x1, y1, text, used=None, h=TB):
    # used: True — задействованный блок МК (жирная рамка), иначе — обычная рамка
    R(x0, y0, x1, y1, w=USED if used else SU)
    T((x0 + x1) / 2, (y0 + y1) / 2, text, h)

def dashed(x0, y0, x1, y1):
    ax.add_patch(_Rect((x0, y0), x1 - x0, y1 - y0, fill=False, lw=SW * MM, ec='k', ls=(0, (6, 3))))

def bus(pts):
    L(pts, 0.8)

def arr(x, y, d, l=2.6, b=0.8):
    vx, vy = {'r': (1, 0), 'l': (-1, 0), 'u': (0, 1), 'd': (0, -1)}[d]
    bx_, by_ = x - vx * l, y - vy * l
    ax.add_patch(Polygon([(x, y), (bx_ - vy * b, by_ + vx * b), (bx_ + vy * b, by_ - vx * b)],
                         closed=True, fc='k', ec='k', lw=0.1))

# ============================== Шины питания ===============================
YP, YG = 76, 64                        # +5 В и общий провод
XP0, XG0, XP1, XG1 = 52, 27, 398, 394
bus([(XP0, YP), (XP1, YP)]); L([(XG0, YG), (XG1, YG)], 0.5)
T(250, YP + 2.4, '+5 В', TP); T(140, YG - 2.4, 'Общий провод', TP)

# ============================== USB: XS1 и DD2 ==============================
xs1 = table(24, 270, 'XS1', 'USB', ('Конт.', 'Цепь'), (9, 12),
            [('2', 'D−'), ('3', 'D+'), ('1', 'VBUS'), ('4', 'GND')], side='r')
# VBUS -> шина +5 В
# питание: USB (VBUS) -> контроллер заряда -> аккумулятор -> выключатель -> повышающий преобразователь -> +5 В
# узел питания — под XS1: батарея 3xAA -> выключатель -> повышающий преобразователь -> +5 В
PX0, PX1, PY0, PY1 = 23, 62, 96, 206
R(PX0, PY0, PX1, PY1, w=SU)
T((PX0 + PX1) / 2, PY1 - 4, 'Узел питания', TB)
GX = 27                                            # общий провод внутри узла
blk(31, 174, 58, 194, 'Батарея GB1\n3 элемента AA\n4,5 В')
blk(31, 148, 58, 164, 'Выключатель\nSA1')
blk(31, 106, 58, 138, 'Повышающий\nпреобразователь\nDA1 MT3608\n5 В')
wire((44.5, 174), (44.5, 164)); wire((44.5, 148), (44.5, 138))
wire((GX, PY1), (GX, PY0))
for y in (178, 110):
    wire((31, y), (GX, y)); dot(GX, y)
# USB: VBUS — только питание DD2; GND — общий провод
vb = xs1['1']; wire(vb, (54, vb[1]), (54, 214))
gg = xs1['4']; wire(gg, (50, gg[1]), (50, 209), (GX, 209), (GX, PY1))
wire((XP0, 106), (XP0, YP)); T(XP0 + 1.5, PY0 - 3, '+5 В', 1.8, ha='left')
wire((GX, PY0), (GX, YG)); T(GX + 1.5, PY0 - 3, 'GND', 1.8, ha='left')

DX0, DX1, DY0, DY1 = 56, 124, 222, 272
R(DX0, DY0, DX1, DY1)
T(66, DY1 + 4, 'DD2  CH340C (USB–UART)', TP, ha='left')
blk(59, 248, 89, 268, 'Приемопередатчик\nUSB')
blk(93, 248, 121, 268, 'Преобразователь\nпротокола\nUSB–UART')
blk(59, 227, 89, 243, 'Тактовый\nгенератор\n12 МГц')
blk(93, 227, 121, 243, 'Стабилизатор\n3,3 В')
wire(xs1['2'], (59, xs1['2'][1])); wire(xs1['3'], (59, xs1['3'][1]))
wire((89, 258), (93, 258))
wire((74, 243), (74, 248)); wire((107, 243), (107, 246), (86, 246), (86, 248))
# питание DD2
wire((54, 214), (62, 214), (62, DY0))        # DD2 питается от VBUS
wire((70, DY0), (70, 212), (50, 212)); dot(50, 212)
T(62, DY0 + 2.2, 'VCC', 2.0); T(70.5, DY0 + 2.2, 'GND', 2.0)

# ============================== DD1 — микроконтроллер =======================
MX0, MX1, MY0, MY1 = 132, 290, 84, 276
R(MX0, MY0, MX1, MY1, w=S)
T((MX0 + MX1) / 2, MY1 + 4, 'DD1  ATmega168PA — микроконтроллер', TR)
B1, B2 = 189, 241
bus([(B1, 268), (B1, 90), (B2, 90), (B2, 268)])
T(B1 + 2.6, 98, 'Шина\nданных', 2.0, ha='left')
colA = [('Флеш-память программ\n16 Кбайт', 252, 268, True),
        ('Ядро AVR: АЛУ,\n32 регистра, счетчик\nкоманд, прерывания', 224, 248, True),
        ('ОЗУ 1 Кбайт', 210, 220, True),
        ('EEPROM 512 байт', 196, 206, True),
        ('Логика\nпрограммирования', 180, 192, False),
        ('debugWIRE', 168, 176, False),
        ('Сторожевой таймер', 154, 164, True),
        ('Контроль питания\nи сброс', 136, 150, True),
        ('Генераторы,\nформирование\nтактов', 112, 130, True)]
for t, y0, y1, u in colA:
    blk(137, y0, 184, y1, t, u); wire((184, (y0 + y1) / 2), (B1, (y0 + y1) / 2))
colB = [('USART0', 258, 268, True), ('SPI', 245, 254, False), ('TWI', 232, 241, False),
        ('Т/С0 (8 бит)', 219, 228, True), ('Т/С1 (16 бит)', 206, 215, False), ('Т/С2 (8 бит)', 193, 202, True),
        ('АЦП', 160, 172, True), ('Аналоговый\nкомпаратор', 145, 156, False),
        ('Источник\nопорного\nнапряжения', 126, 141, False)]
for t, y0, y1, u in colB:
    blk(194, y0, 236, y1, t, u); wire((B1, (y0 + y1) / 2), (194, (y0 + y1) / 2))
ports = [('Порт D\nPD0–PD7', 222, 268), ('Порт B\nPB0–PB5', 178, 216), ('Порт C\nPC0–PC5', 130, 172)]
for t, y0, y1 in ports:
    blk(246, y0, 284, y1, t, True); wire((B2, (y0 + y1) / 2), (246, (y0 + y1) / 2))
# альтернативные функции выводов
wire((236, 263), (246, 263))
wire((236, 166), (246, 166))
# питание DD1
for x, t, yb in ((150, 'VCC', YP), (160, 'AVCC', YP), (186, 'GND', YG)):
    wire((x, yb), (x, MY0)); dot(x, yb); T(x, MY0 + 2.4, t, 2.0)

# ============================== Сброс и кварц — блоками =====================
YR = 143
blk(94, 136, 122, 150, 'Узел сброса\n(R1, SB1, C8)')
wire((122, YR), (MX0, YR)); T(130, YR + 2, 'RESET', 2.0, ha='right')
wire((DX1, 233), (126, 233), (126, 156), (109, 156), (109, 150))   # автосброс от DTR
T(DX1 + 1, 235, 'DTR', 2.0, ha='left')
blk(94, 112, 122, 130, 'Кварцевый\nрезонатор 16 МГц\n(BQ1, C4, C5)')
wire((122, 125), (MX0, 125)); wire((122, 117), (MX0, 117))
T(130, 127, 'XTAL1', 2.0, ha='right'); T(130, 119, 'XTAL2', 2.0, ha='right')

# RXD, TXD: DD2 <-> порт D (поверх DD1)
YT = 287
bus([(DX1, 262), (129, 262), (129, YT), (294, YT), (294, 264), (MX1, 264)])
T(212, YT + 2.2, 'RXD, TXD', TP)
wire((284, 264), (MX1, 264))

# индикатор питания между шинами
for x0, x1, t in ((204, 234, 'Индикатор питания\n(R2, HL1)'),):
    R(x0, YG + 2, x1, YP - 2); T((x0 + x1) / 2, (YG + YP) / 2, t, 2.0)
    for x in ((x0 + x1) / 2,):
        wire((x, YP - 2), (x, YP)); dot(x, YP); wire((x, YG + 2), (x, YG)); dot(x, YG)

# ============================== Выходы портов ===============================
# порт D: RS, E (ЖКИ) и BTN1–BTN4 (кнопки); порт B: DB4–DB7 (ЖКИ), SND; порт C: LED1–LED4
YRS, YBT, YDB, YSN, YLD = 250, 232, 206, 190, 150
XDB, XBT, XLD = 304, 312, 306
for y in (YRS, YBT, YDB, YLD):
    wire((284, y), (MX1, y))
wire((284, YSN), (MX1, YSN))
bus([(MX1, YRS), (320, YRS)]); bus([(MX1, YDB), (XDB, YDB), (XDB, YRS)]); dot(XDB, YRS)
T(296, YRS + 2, 'RS, E', 2.0); T(296, YDB + 2, 'DB4–DB7', 2.0)
bus([(MX1, YBT), (XBT, YBT), (XBT, 97)]); T(298, YBT + 2, 'BTN1–BTN4', 2.0)
bus([(MX1, YLD), (XLD, YLD), (XLD, 167)]); bus([(XLD, YLD), (XLD, 89)]); dot(XLD, YLD)
T(297, YLD + 2, 'LED1–LED4', 2.0)
# излучатель
wire((MX1, YSN), (298, YSN), (298, 188.5))
buzzer(298, 181, 'v', 'HA1', '')
gnd(298, 173.5)
T(293, YSN + 2, 'SND', 2.0)

# ============================== HG1 — ЖКИ ==================================
LX0, LX1, LY0, LY1 = 316, 404, 198, 280
R(LX0, LY0, LX1, LY1, w=S)
T((LX0 + LX1) / 2, LY1 + 4, 'HG1  MT-16S2H — ЖКИ 2×16', TP)
blk(320, 244, 346, 276, 'Интерфейс\nс МК\n(4 бита)')
blk(352, 264, 400, 276, 'Регистр команд')
blk(352, 248, 400, 260, 'Регистр данных')
blk(320, 224, 358, 238, 'ОЗУ отображения\nDDRAM')
blk(364, 224, 400, 238, 'Знакогенератор\nCGROM, CGRAM')
blk(320, 210, 400, 218, 'Формирователи сигналов строк и столбцов')
blk(320, 201, 370, 207, 'ЖК-панель 2×16 символов', h=2.0)
wire((378, 204), (370, 204))   # подсветка освещает панель
blk(378, 201, 400, 207, 'Подсветка', h=2.0)
wire((346, 270), (352, 270)); wire((346, 254), (352, 254))
wire((376, 248), (376, 241), (339, 241), (339, 238)); wire((376, 241), (382, 241), (382, 238))
wire((376, 264), (376, 260))
wire((339, 224), (339, 218)); wire((382, 224), (382, 218)); wire((360, 210), (360, 207))
# V0 и R/W — на общий провод
wire((320, 247), (LX0, 247)); wire((LX0, 247), (311, 247)); gnd(311, 247)
T(LX0 + 1, 245.5, '', 2.0)
T(318, 241.5, 'V0, R/W', 1.8, ha='left')
# питание HG1 — справа
wire((XP1, YP), (XP1, 201)); wire((XG1, YG), (XG1, 201))   # питание подсветки (A, K)
T(XP1 - 1, LY0 + 1.8, '', 1.8)

# ============================== Кнопки со светодиодами ======================
for k in range(4):
    top = 182 - 26 * k
    y0, y1 = top - 20, top - 2
    blk(322, y0, 384, y1, 'Кнопка с подсветкой %d\n(SB%d, HL%d, R%d)' % (k + 1, k + 2, k + 2, k + 5))
    yb, yl = y1 - 5, y0 + 5
    wire((XBT, yb), (322, yb)); dot(XBT, yb) if k < 3 else None
    T(317, yb + 1.6, 'BTN%d' % (k + 1), 1.8)
    wire((XLD, yl), (322, yl)); dot(XLD, yl) if k not in (0, 3) else None
    T(317, yl + 1.6, 'LED%d' % (k + 1), 1.8)
    wire((384, (y0 + y1) / 2), (XG1, (y0 + y1) / 2)); dot(XG1, (y0 + y1) / 2)

# ============================== Обозначения и пояснения =====================
R(26, 52, 38, 57, w=USED); T(40, 54.5, '— блок МК, задействованный в устройстве', TP, ha='left')
R(116, 52, 128, 57, w=SU); T(130, 54.5, '— остальные блоки', TP, ha='left')
notes = ['Назначение задействованных блоков DD1:',
         'флеш-память — программа и загрузчик; ОЗУ — переменные; EEPROM — игроки и рекорды;',
         'Т/С0 — отсчет времени реакции; Т/С2 — прерывания для генерации звука (вывод PB4 переключается',
         'программно); АЦП (ADC5) — начальное значение генератора случайных чисел; USART0 и сторожевой',
         'таймер — загрузчик (прошивка по USB).',
         'Питание: батарея GB1 (3 элемента AA) через выключатель SA1 и преобразователь DA1 — шина +5 В: DD1, HG1,',
         'индикатор HL1. DD2 питается от USB (VBUS) только при подключении к компьютеру. Ток подсветки HG1',
         'ограничен резистором до 25 мА. Светодиоды кнопок и излучатель HA1 питаются от выводов DD1.']
for i, t in enumerate(notes):
    T(26, 46 - 4.2 * i, t, TP, ha="left")

fig.savefig(OUT)
print('ok', OUT)
