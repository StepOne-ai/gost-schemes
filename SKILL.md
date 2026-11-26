---
name: gost-schemes
description: Чертит схемы ЕСКД (структурная Э1, функциональная Э2, принципиальная Э3) в векторный PDF со шрифтом ГОСТ тип А, рамкой и штампом; если тип схемы не назван — спрашивает.
---

# Схемы по ЕСКД в векторный PDF

Лист строится в Python (matplotlib) прямо в PDF: каждая линия и каждая буква — вектор, текст переведён в контуры шрифта OpenGost Type A с наклоном 75°, поэтому PDF выглядит одинаково везде и не зависит от установленных шрифтов. Вся геометрия — в миллиметрах. Библиотека `gost_sheet.py` (в конце файла) содержит рамку, основную надпись форма 1, текст, УГО, микросхемы, таблицы, метки цепей и блоки для структурных схем.

## 0. Сначала выясни, какую схему делать

Если пользователь не назвал тип схемы, спроси через AskUserQuestion (один вопрос, варианты):
- **Структурная (Э1)** — блоки и связи между ними;
- **Функциональная (Э2)** — функциональные части, внутренняя структура МК, сигналы и питание;
- **Принципиальная (Э3)** — все элементы с УГО, позиционными обозначениями и цепями;
- **Перечень элементов (ПЭ3)** — пока не поддерживается: если выбрали его, скажи, что этот раздел скилла ещё не сделан, и предложи начать со схемы.

В том же вопросе (только если этого нет в разговоре, памяти или файлах проекта) уточни: формат (А3/А4), обозначение документа (например `РК.МПС.ИУ6-00Б.001 Э3`), наименование изделия, «Разраб.»/«Провер.», организацию и группу. Состав схемы бери из того, что уже есть: прошлые генераторы, РПЗ, прошивка, плата KiCad, перечень. Не выдумывай элементы.

## 1. Окружение

- Если скилл установлен из репозитория https://github.com/StepOne-ai/gost-schemes, рядом с SKILL.md уже лежат `gost_sheet.py` и `fonts/` — бери их оттуда (скопируй `gost_sheet.py` к генератору). Раздел «gost_sheet.py» в конце этого файла — та же библиотека на случай, если доступен только SKILL.md.
- Нужны `matplotlib` и `fontTools` (`python3 -c "import matplotlib, fontTools"`).
- Шрифт **OpenGostTypeA-Regular.ttf** (тип Б — OpenGostTypeB — только по просьбе). Где искать, по порядку:
  1. путь, который дал пользователь, или переменная `GOST_FONT`;
  2. `fonts/` в папке скилла; папка рядом с генератором или папка курсовой (`opengostfont-ttf-0.3/`), архив `gost_schemes_kit.zip` пользователя;
  3. проект claude.ai «МПС Курсовая»: `мпс курсовая/opengostfont-ttf-0.3/OpenGostTypeA-Regular.ttf` (Projects → `project_read`, вернётся `local_file`);
  4. иначе попроси приложить файл шрифта. **Никогда не подменяй шрифт другим.**
- Запиши библиотеку из раздела «gost_sheet.py» в файл рядом с генератором. Для каждого листа — свой генератор `gen_<код>.py` (`gen_e1.py`, `gen_e3.py`) в папке пользователя рядом с результатом: правки потом делаются в нём и лист перегенерируется.
- Если папка пользователя подключена и есть `device_bash` — генерируй там; иначе в рабочей папке и отдай файл.
- Перед правкой существующего генератора сделай копию (`gen_e3_backup_<что>.py`) и копию PDF.

## 2. Правила оформления (жёстко)

**Шрифт (ГОСТ 2.304, тип А, наклон 75°).** Высота = высота прописных; только ряд 2,5 / 3,5 / 5 / 7 / 10 / 14 / 20 мм (`T()` падает на других — так и надо). Один вид надписи — один размер на всём листе:
- 3,5 — позиционные обозначения (R1, DD1, XS1), тип микросхем и соединителей над УГО, надписи в основном поле микросхем (MCU, USB/UART), наименования в графе 1, «МГТУ…», заголовки таблиц, «Копировал», «Формат»;
- 2,5 — номиналы, номера и метки выводов, имена цепей, ячейки таблиц, графы штампа, подписи связей, примечание;
- 5 — обозначение документа в графе 2 (если не влезает в 112 мм — 3,5).
Обозначение и номинал в одну строку («FU1 0,5 А») — **на общей базовой линии** (`va='baseline'`), разный размер допустим. Межстрочный шаг 1,75h.

**Линии.** Рамка и штамп 0,5 (тонкие в штампе 0,25); УГО 0,4; линии связи 0,3; контур основных элементов (микросхемы, модули) 0,7 — и тогда примечание «Основные элементы схемы … выделены утолщенной линией».

**Рамка и штамп (ГОСТ 2.104, 2.301).** Поля 20 мм слева (подшивка), 5 мм с остальных сторон; для A4 альбомного по образцу кафедры — подшивка сверху (`binding='top'`). Штамп форма 1, 185×55, колонки 7/10/23/15/10. Доп. графы 19–23 (Инв. № подл., Подп. и дата, Взам. инв. №, Инв. № дубл., Подп. и дата) и «Перв. примен.», «Справ. №».
- графа 2 (верхняя большая) и графа 26 (70×14, повернута на 180°) — **обозначение документа с кодом** (Э1/Э2/Э3), не название;
- графа 1 — наименование изделия, ниже наименование документа («Схема электрическая принципиальная»);
- «Изм.», «Разраб.» и т. д. — с точкой, отступ 1 мм от линии;
- под рамкой «Копировал» и «Формат А3».

**Примечание (ГОСТ 2.316, 2.105)** — над основной надписью, по её левому краю. Одно примечание: «Примечание — Текст…» — после тире с **прописной**.

**Соединения (ГОСТ 2.702).**
- Точка — только в Т-узле (сходятся 3 и более проводника). На изломе (угол) точки нет. Проверь каждую шину: верхний конец — угол без точки, все промежуточные отводы и нижний отвод, если шина идет дальше (на метку GND), — с точкой.
- Цепи вне листа — адресные метки: линия, зачерненная стрелка, имя цепи (`tag`). Сигналы называть по назначению (RXD, BTN1, LED1, SND), питание — VCC/GND. Знак земли — один на лист, остальное — метками GND.
- Выводы питания микросхем, не показанные на УГО, — таблица «Подключение питания» (Поз. обозн. | VCC | GND). Это **не элемент**, позиционного обозначения у неё нет; располагай её свободно, не впритык к УГО.

**Элементы.**
- Микросхема (ГОСТ 2.743): основное поле + поля меток, номера выводов над линиями, обозначение и тип над УГО (оба 3,5).
- Соединитель — таблица «Конт. | Цепь», над ней обозначение и тип на общей базовой линии (`table`).
- Двухвыводные: горизонтальные — обозначение сверху, номинал снизу (или оба сверху в строку, если снизу тесно); вертикальные — справа столбиком. Светодиод по горизонтали — подписи снизу (сверху стрелки излучения). Излучатель — номинал ближе к линии (≈2 мм).
- Позиционные обозначения — ГОСТ 2.710 (R, C, L, VD, HL, SB, SA, FU, GB, BQ, HA, HG, DD, DA, XS/XP).

**Зазоры.** Текст не касается линий: ≥1 мм до линий и символов (абсолютный минимум 0,5 мм), подписи не стоят ближе к чужому элементу, чем к своему. Тексты в ячейках — не ближе 1 мм к границам.

**Структурная (Э1).** Блоки — прямоугольники 0,4 (главный — 0,5…0,7) с названием 3,5; связи — линии со стрелками направления (двунаправленные — стрелки с обоих концов), подписи связей 2,5 над линией, без наложений; линии без пересечений по возможности, ортогонально; питание и канал программирования показывать, если требует руководитель.
**Функциональная (Э2).** Функциональные части (блоки МК по даташиту: задействованные — утолщенной рамкой, остальные — тонкой), внешние узлы с позиционными обозначениями, группы — штриховые рамки (`box(..., dash=(4, 2))`), шины питания с отводами ко всем потребителям, легенда/примечание о назначении блоков.
**Принципиальная (Э3).** Все элементы, цепи и номера выводов; перечень элементов — отдельным ПЭ3 (пока вне скилла) или таблицей на листе.

## 3. Проверка — обязательна перед отдачей

1. `pdffonts out.pdf` — список шрифтов пуст (всё в контурах).
2. Рендер 300 dpi (`pdftoppm -r 300 -png`) и разрезка на 4×3 фрагмента с перекрытием 60 px; **просмотри каждый фрагмент**, спорные места — отдельными кропами. Ищи: текст на линиях, слипшиеся подписи, подпись ближе к соседу, точки на углах, Т-узлы без точек, оборванные линии.
3. Замерь в пикселях (300 dpi = 11,81 px/мм) высоты и базовые линии сомнительных пар и зазоры в тесных местах (≥1 мм).
4. Сверь штамп: графы 1/2/26, точки в сокращениях, «Формат», примечание с прописной.
5. Сверь цепи с источником (прошивка, плата, РПЗ): номера выводов, имена сигналов, номиналы.
Сообщи, что проверено и что нашлось; если пользователь пришлёт PDF «на проверку» — проходи тот же список и называй конкретные места.

## 4. Перечень элементов (ПЭ3)

Пока не реализован — будет добавлен позже.

## Шаблон генератора

```python
import sys; sys.path.insert(0, '.')
from gost_sheet import Sheet, TR, TV, TP
s = Sheet('A3')                                   # Sheet('A4', binding='top') — по образцу кафедры
s.frame('РК.МПС.ИУ6-00Б.001 Э3', 'Тренажер реакции и памяти', 'Схема электрическая\nпринципиальная',
        people={'Разраб.': 'Иванов И. И.', 'Провер.': 'Петров П. П.'})
xs1 = s.table(28, 262, 'XS1', 'USB', ('Конт.', 'Цепь'), (10, 13), [('1', '+5 В'), ('2', 'D−'), ('3', 'D+')])
f = s.fuse(64, xs1['1'][1], 'h', 'FU1', '0,5 А'); s.wire(xs1['1'], f[0]); s.tag(f[1], 'VBUS')
dd = s.ic(180, 266, 'DD1', 'MCU', 'ATmega168PA-PU', [('1', 'RESET')], [('2', 'PD0/RXD')], 16, 14, 22)
s.tag(dd['2'], 'RXD'); s.tag(dd['1'], 'RESET', 'l')
s.table(149, 104, '', '', ('Поз. обозн.', 'VCC', 'GND'), (24, 18, 26), [('DD1', '7, 20', '8, 22')],
        stubs=False, heading='Подключение питания')
s.note('Примечание — Основные элементы схемы DD1 выделены утолщенной линией.')
s.save(sys.argv[1] if len(sys.argv) > 1 else 'e3.pdf')
```
Двухвыводные элементы возвращают концы выводов `(p1, p2)`, `ic`/`table` — словарь `{номер: конец вывода}`; провода — `wire(p, ..., q)`, точки — `dot(x, y)` только в Т-узлах.

## gost_sheet.py

```python
# gost_sheet.py — лист схемы ЕСКД в matplotlib -> векторный PDF.
# Рамка и основная надпись форма 1 (ГОСТ 2.104), форматы (ГОСТ 2.301),
# шрифт ГОСТ 2.304 тип А с наклоном 75° — текст контурами (в PDF нет шрифтов),
# УГО по ГОСТ 2.728, 2.730, 2.741, 2.743, 2.755, 2.768, 2.723.
# Координаты — миллиметры от левого нижнего угла листа, y вверх.
import os, glob, math
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import Rectangle, PathPatch, Polygon, Arc, Circle
from matplotlib.textpath import TextPath
from matplotlib.transforms import Affine2D

GOST_SIZES = (2.5, 3.5, 5, 7, 10, 14, 20)   # ГОСТ 2.304, высота прописных, мм
FORMATS = {'A4': (297, 210), 'A3': (420, 297), 'A2': (594, 420), 'A4P': (210, 297)}
MM = 72 / 25.4
S, S2 = 0.5, 0.25          # рамка/штамп: основная и тонкая
SM = 0.7                   # контур основных элементов (микросхемы, модули)
SU = 0.4                   # линии УГО
SW = 0.3                   # линии связи
TR, TV, TP = 3.5, 2.5, 2.5 # позиционное обозначение / номинал, тип / выводы, цепи, таблицы
PITCH, LEAD, TAGL = 5.0, 7.5, 5.0
FONT_NAME = 'OpenGostTypeA-Regular.ttf'


def find_font(extra=()):
    """Ищет OpenGost Type A: явные пути, переменная GOST_FONT, рядом со скриптом, $HOME/mnt/**, /mnt/**."""
    cands = list(extra) + [os.environ.get('GOST_FONT', '')]
    here = os.path.dirname(os.path.abspath(__file__))
    cands += [os.path.join(here, FONT_NAME), os.path.join(here, 'fonts', FONT_NAME)]
    for p in cands:
        if p and os.path.exists(p):
            return p
    for root in (os.path.expanduser('~/mnt'), '/mnt/user-data', '/tmp'):
        for pat in (FONT_NAME, '*OpenGostTypeA*.ttf'):
            p = next(glob.iglob(os.path.join(root, '**', pat), recursive=True), None)
            if p:
                return p
    raise SystemExit('Нет шрифта OpenGostTypeA-Regular.ttf: передай путь в Sheet(font=...) или GOST_FONT')


def cap_ratio(path):
    """Высота прописной 'H' в долях em — чтобы h задавал именно высоту прописных по ГОСТ."""
    from fontTools.ttLib import TTFont
    from fontTools.pens.boundsPen import BoundsPen
    f = TTFont(path); gs = f.getGlyphSet(); p = BoundsPen(gs)
    gs[f.getBestCmap()[ord('H')]].draw(p)
    return (p.bounds[3] - p.bounds[1]) / f['head'].unitsPerEm


class Sheet:
    def __init__(self, fmt='A3', font=None, binding='left'):
        """binding='left' — поле подшивки 20 мм слева (обычный лист);
        binding='top' — для A4 альбомного по образцу кафедры: поле 20 мм сверху, доп. графы вдоль верха."""
        self.fmt, self.binding = fmt, binding
        self.W, self.H = FORMATS[fmt]
        font = font or find_font()
        fm.fontManager.addfont(font)
        self.FP = fm.FontProperties(fname=font)
        self.CAP = cap_ratio(font)
        self.slant = math.tan(math.radians(15))
        self.fig = plt.figure(figsize=(self.W / 25.4, self.H / 25.4))
        self.ax = ax = self.fig.add_axes([0, 0, 1, 1])
        ax.set_xlim(0, self.W); ax.set_ylim(0, self.H); ax.axis('off')
        if binding == 'top':
            self.FX0, self.FY0, self.FX1, self.FY1 = 5, 5, self.W - 5, self.H - 20
        else:
            self.FX0, self.FY0, self.FX1, self.FY1 = 20, 5, self.W - 5, self.H - 5

    # ------------------------------------------------------------ примитивы
    def T(self, x, y, s, h=TV, ha='center', va='center', rot=0):
        """Текст контурами. h — высота прописных из ряда ГОСТ 2.304.
        va='center' — (x, y) центр блока строк; va='baseline' — y базовая линия первой строки.
        Обозначение и номинал в одну строку ставь с va='baseline' и одинаковым y."""
        assert h in GOST_SIZES, f'высота {h} мм не из ряда ГОСТ 2.304 {GOST_SIZES}'
        em = h / self.CAP
        lines = s.split('\n'); n = len(lines); pitch = h * 1.75
        for i, line in enumerate(lines):
            if not line.strip():
                continue
            tp = TextPath((0, 0), line, size=em, prop=self.FP)
            w = tp.get_extents().x1
            dx = {'left': 0, 'center': -w / 2, 'right': -w}[ha]
            yb = -i * pitch if va == 'baseline' else ((n - 1) / 2 - i) * pitch - h / 2
            tr = (Affine2D().skew(math.atan(self.slant), 0).translate(dx, yb)
                  .rotate_deg(rot).translate(x, y))
            self.ax.add_patch(PathPatch(tr.transform_path(tp), fc='k', ec='none', lw=0))

    def text_width(self, s, h):
        return TextPath((0, 0), s, size=h / self.CAP, prop=self.FP).get_extents().x1

    def L(self, pts, w=SW, dash=None):
        xs, ys = zip(*pts)
        kw = dict(ls=(0, dash)) if dash else {}
        self.ax.plot(xs, ys, color='k', lw=w * MM, solid_capstyle='butt', solid_joinstyle='miter', **kw)

    def ln(self, x1, y1, x2, y2, w=S):
        self.L([(x1, y1), (x2, y2)], w)

    def R(self, x0, y0, x1, y1, w=SU, dash=None):
        kw = dict(ls=(0, dash)) if dash else {}
        self.ax.add_patch(Rectangle((min(x0, x1), min(y0, y1)), abs(x1 - x0), abs(y1 - y0),
                                    fill=False, lw=w * MM, ec='k', **kw))

    def dot(self, x, y):
        """Точка соединения — ТОЛЬКО в Т-узле (3+ проводника). На изломе (угле) точку не ставить."""
        self.ax.add_patch(Circle((x, y), 0.6, color='k'))

    def wire(self, *pts):
        self.L(list(pts))

    def arrowhead(self, tip, d, filled=True, l=3.0, b=0.9):
        vx, vy = {'r': (1, 0), 'l': (-1, 0), 'u': (0, 1), 'd': (0, -1)}[d]
        x, y = tip; bx, by = x - vx * l, y - vy * l
        p1, p2 = (bx - vy * b, by + vx * b), (bx + vy * b, by - vx * b)
        if filled:
            self.ax.add_patch(Polygon([tip, p1, p2], closed=True, fc='k', ec='k', lw=0.1))
        else:
            self.L([p1, tip, p2])

    # ------------------------------------------------------------ рамка и штамп
    def frame(self, designation, name, doc_title, people=None, org='МГТУ им. Н. Э. Баумана\nГруппа ИУ6-00Б',
              sheet=1, sheets=1, lit=('', '', ''), copy_label=True):
        """designation — обозначение документа с кодом (графы 2 и 26), напр. 'РК.МПС.ИУ6-00Б.001 Э3'.
        name — наименование изделия, doc_title — наименование документа ('Схема электрическая\\nпринципиальная');
        оба идут в графу 1. people — {'Разраб.': 'Иванов И. И.', 'Провер.': '...'}."""
        T, ln = self.T, self.ln
        FX0, FY0, FX1, FY1 = self.FX0, self.FY0, self.FX1, self.FY1
        self.R(FX0, FY0, FX1, FY1, w=S)
        if self.binding == 'top':
            def cells(x0, lst):
                x = x0
                for wd, t in lst:
                    self.R(x, FY1, x + wd, FY1 + 12, w=S); ln(x, FY1 + 7, x + wd, FY1 + 7)
                    T(x + wd / 2, FY1 + 9.5, t, 2.5); x += wd
            cells(FX0, [(25, 'Инв. № подл.'), (35, 'Подп. и дата'), (25, 'Взам. инв. №'),
                        (25, 'Инв. № дубл.'), (35, 'Подп. и дата')])
            cells(FX1 - 120, [(60, 'Справ. №'), (60, 'Перв. примен.')])
        else:
            ys = [0, 25, 60, 85, 110, 145]
            for x in (8, 13): ln(x, FY0, x, FY0 + 145)
            for y in ys: ln(8, FY0 + y, 20, FY0 + y)
            for a, b, t in zip(ys, ys[1:], ['Инв. № подл.', 'Подп. и дата', 'Взам. инв. №', 'Инв. № дубл.', 'Подп. и дата']):
                T(10.5, FY0 + (a + b) / 2, t, 2.5, rot=90)
            for x in (8, 13): ln(x, FY1, x, FY1 - 120)
            for y in (0, 60, 120): ln(8, FY1 - y, 20, FY1 - y)
            T(10.5, FY1 - 30, 'Перв. примен.', 2.5, rot=90); T(10.5, FY1 - 90, 'Справ. №', 2.5, rot=90)
        # графа 26 — обозначение документа, повернута на 180°
        self.R(FX0, FY1 - 14, FX0 + 70, FY1, w=S)
        T(FX0 + 35, FY1 - 7, designation, 3.5, rot=180)
        # основная надпись форма 1, 185×55
        X0, Y0 = FX1, FY0
        sx = lambda d: X0 - d
        sy = lambda d: Y0 + d
        self.sx, self.sy = sx, sy
        self.R(sx(185), sy(0), sx(0), sy(55), w=S)
        for dx in (168, 145, 130, 120): ln(sx(dx), sy(0), sx(dx), sy(55))
        ln(sx(178), sy(30), sx(178), sy(55))
        for i in range(1, 11):
            ln(sx(185), sy(5 * i), sx(120), sy(5 * i), S if i in (6, 7) else S2)
        ln(sx(120), sy(40), sx(0), sy(40)); ln(sx(120), sy(15), sx(0), sy(15))
        ln(sx(50), sy(0), sx(50), sy(40)); ln(sx(50), sy(35), sx(0), sy(35)); ln(sx(50), sy(20), sx(0), sy(20))
        for dx in (45, 40): ln(sx(dx), sy(20), sx(dx), sy(35), S2)
        ln(sx(35), sy(20), sx(35), sy(35)); ln(sx(18), sy(20), sx(18), sy(35)); ln(sx(30), sy(15), sx(30), sy(20))
        T(sx(184), sy(32.5), 'Изм.', 2.5, ha='left')
        for x, t in ((173, 'Лист'), (156.5, '№ докум.'), (137.5, 'Подп.'), (125, 'Дата')):
            T(sx(x), sy(32.5), t, 2.5)
        roles = ('Разраб.', 'Провер.', 'Т.контр.', 'Реценз.', 'Н.контр.', 'Утверд.')
        for i, t in enumerate(roles):
            T(sx(184), sy(27.5 - 5 * i), t, 2.5, ha='left')
            if people and people.get(t):
                T(sx(167), sy(27.5 - 5 * i), people[t], 2.5, ha='left')
        # графа 2 — обозначение документа
        T(sx(60), sy(47.5), designation, 5 if self.text_width(designation, 5) < 112 else 3.5)
        # графа 1 — наименование изделия и документа (ширина 70 мм)
        lines = [name] + doc_title.split('\n')
        pitch = 3.5 * 1.75
        y0 = sy(27.5) + (len(lines) - 1) / 2 * pitch
        for i, t in enumerate(lines):
            assert self.text_width(t, 3.5) < 66, f'строка «{t}» не влезает в графу 1 (70 мм)'
            T(sx(85), y0 - i * pitch, t, 3.5)
        T(sx(42.5), sy(37.5), 'Лит.', 2.5); T(sx(26.5), sy(37.5), 'Масса', 2.5); T(sx(9), sy(37.5), 'Масшт.', 2.5)
        for x, t in zip((47.5, 42.5, 37.5), lit):
            if t: T(sx(x), sy(27.5), t, 2.5)
        T(sx(44), sy(17.5), 'Лист', 2.5); T(sx(35), sy(17.5), str(sheet), 2.5)
        T(sx(22), sy(17.5), 'Листов', 2.5); T(sx(8), sy(17.5), str(sheets), 2.5)
        T(sx(46), sy(7.5), org, 3.5, ha='left')
        if copy_label:
            T(sx(100), FY0 - 2.6, 'Копировал', 3.5)
            T(sx(25), FY0 - 2.6, 'Формат ' + self.fmt.replace('P', '').replace('A', 'А'), 3.5)

    def note(self, text):
        """Примечание над основной надписью (ГОСТ 2.316). Одно примечание: 'Примечание — Текст с прописной'."""
        self.T(self.sx(185), self.sy(55) + 4, text, TV, ha='left')

    def save(self, out):
        self.fig.savefig(out)
        plt.close(self.fig)
        return out

    # ------------------------------------------------------------ подписи элементов
    def refval(self, cx, cy, o, ref, val, dy=4.5, inline=False):
        """Горизонтальный элемент: обозначение сверху, номинал снизу; inline=True — оба сверху в строку
        на ОБЩЕЙ базовой линии. Вертикальный — справа столбиком."""
        T = self.T
        if o == 'h' and inline:
            bl = cy + dy + 1.2 - TR / 2
            if val:
                T(cx - 0.8, bl, ref, TR, ha='right', va='baseline'); T(cx + 0.8, bl, val, TV, ha='left', va='baseline')
            else:
                T(cx, bl, ref, TR, va='baseline')
        elif o == 'h':
            if ref: T(cx, cy + dy + 1.2, ref, TR)
            if val: T(cx, cy - dy - 1.2, val, TV)
        else:
            xo = 4 if dy < 5 else 5
            if ref: T(cx + xo, cy + 2.2, ref, TR, ha='left')
            if val: T(cx + xo, cy - 2.6, val, TV, ha='left')

    # ------------------------------------------------------------ УГО (двухвыводные)
    @staticmethod
    def _ends(cx, cy, o, half=7.5):
        return ((cx - half, cy), (cx + half, cy)) if o == 'h' else ((cx, cy + half), (cx, cy - half))

    @staticmethod
    def _rot(cx, cy, o, pts):
        return [(cx + x, cy + y) for x, y in pts] if o == 'h' else [(cx - y, cy - x) for x, y in pts]

    def _leads(self, cx, cy, o, a, half=7.5):
        self.L(self._rot(cx, cy, o, [(-half, 0), (-a, 0)])); self.L(self._rot(cx, cy, o, [(a, 0), (half, 0)]))

    def resistor(self, cx, cy, o, ref, val, inline=False):
        self._leads(cx, cy, o, 5); p = self._rot(cx, cy, o, [(-5, -2), (5, 2)])
        self.R(p[0][0], p[0][1], p[1][0], p[1][1]); self.refval(cx, cy, o, ref, val, inline=inline)
        return self._ends(cx, cy, o)

    def fuse(self, cx, cy, o, ref, val, inline=True):
        e = self.resistor(cx, cy, o, ref, val, inline=inline)
        self.L(self._rot(cx, cy, o, [(-5, 0), (5, 0)]), SU); return e

    def capacitor(self, cx, cy, o, ref, val, polar=False, inline=False):
        r = self._rot; self._leads(cx, cy, o, 0.8)
        self.L(r(cx, cy, o, [(-0.8, -3.5), (-0.8, 3.5)]), SU)
        if polar:
            p = r(cx, cy, o, [(0.8, -3.5), (1.8, 3.5)]); self.R(p[0][0], p[0][1], p[1][0], p[1][1])
            q = r(cx, cy, o, [(-2.6, 2.6)])[0]; self.T(q[0], q[1], '+', TP)
        else:
            self.L(r(cx, cy, o, [(0.8, -3.5), (0.8, 3.5)]), SU)
        self.refval(cx, cy, o, ref, val, 5, inline); return self._ends(cx, cy, o)

    def crystal(self, cx, cy, o, ref, val):
        r = self._rot; self._leads(cx, cy, o, 2.6)
        for x in (-2.6, 2.6): self.L(r(cx, cy, o, [(x, -3), (x, 3)]), SU)
        p = r(cx, cy, o, [(-1.4, -3.5), (1.4, 3.5)]); self.R(p[0][0], p[0][1], p[1][0], p[1][1])
        self.refval(cx, cy, o, ref, val, 5); return self._ends(cx, cy, o)

    def _diode_body(self, cx, cy, o):
        self._leads(cx, cy, o, 2.5)
        self.ax.add_patch(Polygon(self._rot(cx, cy, o, [(-2.5, 2.8), (-2.5, -2.8), (2.5, 0)]), closed=True,
                                  fill=False, lw=SU * MM, ec='k'))

    def diode(self, cx, cy, o, ref, val, inline=True):
        """Анод — первый конец (слева/сверху)."""
        self._diode_body(cx, cy, o); self.L(self._rot(cx, cy, o, [(2.5, -2.8), (2.5, 2.8)]), SU)
        self.refval(cx, cy, o, ref, val, 5, inline); return self._ends(cx, cy, o)

    def schottky(self, cx, cy, o, ref, val, inline=True):
        r = self._rot; self._diode_body(cx, cy, o)
        self.L(r(cx, cy, o, [(1.5, 2.8), (2.5, 2.8), (2.5, -2.8), (3.5, -2.8)]), SU)
        self.L(r(cx, cy, o, [(1.5, 2.8), (1.5, 2.0)]), SU); self.L(r(cx, cy, o, [(3.5, -2.8), (3.5, -2.0)]), SU)
        self.refval(cx, cy, o, ref, val, 5, inline); return self._ends(cx, cy, o)

    def led(self, cx, cy, o, ref, val):
        r = self._rot; self._diode_body(cx, cy, o); self.L(r(cx, cy, o, [(2.5, -2.8), (2.5, 2.8)]), SU)
        for dx in (-0.6, 1.6):           # стрелки излучения — наружу
            a = r(cx, cy, o, [(dx, 3.2), (dx + 2.2, 6.0)]); self.L(a, SW)
            vx, vy = a[1][0] - a[0][0], a[1][1] - a[0][1]; n = math.hypot(vx, vy); vx, vy = vx / n, vy / n
            t = a[1]
            self.ax.add_patch(Polygon([t, (t[0] - 1.4 * vx + 0.5 * vy, t[1] - 1.4 * vy - 0.5 * vx),
                                       (t[0] - 1.4 * vx - 0.5 * vy, t[1] - 1.4 * vy + 0.5 * vx)],
                                      closed=True, fc='k', ec='k', lw=0.1))
        if o == 'h':                      # сверху стрелки излучения — подписи снизу
            if ref: self.T(cx, cy - 5.5, ref, TR)
            if val: self.T(cx, cy - 10.0, val, TV)
        else:
            self.refval(cx, cy, o, ref, val, 6.5)
        return self._ends(cx, cy, o)

    def button(self, cx, cy, o, ref, val=''):
        """Кнопка нажимная с замыкающим контактом (ГОСТ 2.755)."""
        r = self._rot
        self.L(r(cx, cy, o, [(-7.5, 0), (-3, 0)])); self.L(r(cx, cy, o, [(3, 0), (7.5, 0)]))
        self.L(r(cx, cy, o, [(-3, 0), (3.4, 2.4)]), SU)
        self.L(r(cx, cy, o, [(0.4, 1.3), (0.4, 4.5)]), SW); self.L(r(cx, cy, o, [(-1.2, 4.5), (2.0, 4.5)]), SU)
        self.refval(cx, cy, o, ref, val, 6.5); return self._ends(cx, cy, o)

    def switch(self, cx, cy, o, ref, val=''):
        r = self._rot
        self.L(r(cx, cy, o, [(-7.5, 0), (-3, 0)])); self.L(r(cx, cy, o, [(3, 0), (7.5, 0)]))
        self.L(r(cx, cy, o, [(-3, 0), (3.4, 2.6)]), SU)
        self.refval(cx, cy, o, ref, val, 6.5); return self._ends(cx, cy, o)

    def buzzer(self, cx, cy, ref, val):
        """Прибор звуковой сигнализации (ГОСТ 2.741), горизонтально. Номинал ближе к линии — снизу пусто."""
        self._leads(cx, cy, 'h', 3)
        self.ax.add_patch(Arc((cx, cy), 8, 8, theta1=0, theta2=180, lw=SU * MM, ec='k'))
        self.L([(cx - 4, cy), (cx + 4, cy)], SU)
        self.T(cx, cy + 7.2, ref, TR); self.T(cx, cy - 3.6, val, TV)
        return self._ends(cx, cy, 'h')

    def inductor(self, cx, cy, o, ref, val, inline=True):
        self._leads(cx, cy, o, 6)
        for k in range(4):
            c = self._rot(cx, cy, o, [(-4.5 + 3 * k, 0)])[0]
            self.ax.add_patch(Arc(c, 3, 3, angle=0 if o == 'h' else -90, theta1=0, theta2=180, lw=SU * MM, ec='k'))
        self.refval(cx, cy, o, ref, val, 4.5, inline); return self._ends(cx, cy, o)

    def battery(self, cx, cy, ref, val):
        """Батарея (ГОСТ 2.768), вертикально, «+» сверху: длинная тонкая — плюс, короткая толстая — минус."""
        L = self.L
        L([(cx, cy + 10), (cx, cy + 4.5)]); L([(cx, cy - 4.5), (cx, cy - 10)])
        for yl, ys in ((cy + 4.5, cy + 3.0), (cy - 3.0, cy - 4.5)):
            L([(cx - 4.5, yl), (cx + 4.5, yl)], SU); L([(cx - 2.2, ys), (cx + 2.2, ys)], 1.0)
        L([(cx, cy + 3.0), (cx, cy - 3.0)], SW, dash=(2, 1.5))
        self.T(cx - 4.5, cy + 6.5, '+', TP)
        self.T(cx + 6, cy + 2.2, ref, TR, ha='left'); self.T(cx + 6, cy - 2.6, val, TV, ha='left')
        return (cx, cy + 10), (cx, cy - 10)

    def ground(self, x, y):
        """Знак общего провода (один на лист, остальное — метками GND)."""
        self.L([(x, y), (x, y - 3)])
        for k, w in enumerate((5, 3.2, 1.4)):
            self.L([(x - w / 2, y - 3 - 1.1 * k), (x + w / 2, y - 3 - 1.1 * k)], SU)

    # ------------------------------------------------------------ метки, микросхемы, таблицы
    def tag(self, p, text, d='r', length=TAGL):
        """Адресная метка цепи: линия + зачерненная стрелка + имя цепи."""
        x, y = p
        vx, vy = {'r': (1, 0), 'l': (-1, 0), 'u': (0, 1), 'd': (0, -1)}[d]
        e = (x + vx * length, y + vy * length)
        self.wire(p, (e[0] - vx * 3.0, e[1] - vy * 3.0)); self.arrowhead(e, d)
        if d == 'r':   self.T(e[0] + 1.0, y, text, TP, ha='left')
        elif d == 'l': self.T(e[0] - 1.6, y, text, TP, ha='right')
        elif d == 'u': self.T(x, e[1] + 2.4, text, TP)
        else:          self.T(x, e[1] - 2.4, text, TP)
        return e

    def ic(self, cx, ytop, ref, title, val, left, right, wl, wm, wr):
        """Микросхема (ГОСТ 2.743): основное поле + поля меток. left/right — списки (номер, метка) или None (пропуск).
        Обозначение и тип — над УГО, оба TR. Контур — утолщенный (SM). Возвращает {номер: конец вывода}."""
        n = max(len(left), len(right)); hgt = (n + 1) * PITCH
        x0 = cx - wm / 2 - wl; x1 = cx + wm / 2 + wr
        self.R(x0, ytop - hgt, x1, ytop, w=SM)
        if wl: self.ln(cx - wm / 2, ytop - hgt, cx - wm / 2, ytop, SU)
        if wr: self.ln(cx + wm / 2, ytop - hgt, cx + wm / 2, ytop, SU)
        self.T(cx, ytop - 4.5 - title.count('\n') * 3.06, title, TR)
        self.T((x0 + x1) / 2, ytop + 9.6, ref, TR); self.T((x0 + x1) / 2, ytop + 3.8, val, TR)
        pins = {}
        for side, lst in (('l', left), ('r', right)):
            for i, p in enumerate(lst):
                if not p: continue
                num, name = p; y = ytop - PITCH * (i + 1)
                if side == 'l':
                    self.L([(x0, y), (x0 - LEAD, y)]); self.T(x0 - LEAD / 2, y + 1.6, num, TP)
                    self.T(x0 + 1.4, y, name, TP, ha='left'); pins[num] = (x0 - LEAD, y)
                else:
                    self.L([(x1, y), (x1 + LEAD, y)]); self.T(x1 + LEAD / 2, y + 1.6, num, TP)
                    self.T(x1 - 2.0, y, name, TP, ha='right'); pins[num] = (x1 + LEAD, y)
        pins['_box'] = (x0, ytop - hgt, x1, ytop)
        return pins

    def table(self, x0, ytop, ref, title, head, widths, rows, side='r', stubs=True, heading=None):
        """Соединитель таблицей ('Конт.', 'Цепь') с обозначением и типом над ней на общей базовой линии (оба TR),
        или справочная таблица (stubs=False, ref='') — напр. «Подключение питания» (поз. обозн. | VCC | GND)."""
        n = len(rows); hgt = (n + 1) * PITCH; wsum = sum(widths)
        self.R(x0, ytop - hgt, x0 + wsum, ytop)
        xs = [x0]
        for w in widths: xs.append(xs[-1] + w)
        for x in xs[1:-1]: self.ln(x, ytop - hgt, x, ytop, SU)
        self.ln(x0, ytop - PITCH, x0 + wsum, ytop - PITCH, SU)
        for j, h in enumerate(head): self.T((xs[j] + xs[j + 1]) / 2, ytop - PITCH / 2, h, TV)
        pins = {}
        for i, row in enumerate(rows):
            yc = ytop - PITCH * (i + 1.5)
            if i: self.ln(x0, ytop - PITCH * (i + 1), x0 + wsum, ytop - PITCH * (i + 1), SW)
            for j, c in enumerate(row): self.T((xs[j] + xs[j + 1]) / 2, yc, c, TP)
            if stubs:
                if side == 'l': self.L([(x0, yc), (x0 - 2, yc)]); pins[row[0]] = (x0 - 2, yc)
                else: self.L([(x0 + wsum, yc), (x0 + wsum + 2, yc)]); pins[row[0]] = (x0 + wsum + 2, yc)
        if ref:
            self.T(x0, ytop + 1.85, ref, TR, ha='left', va='baseline')
            if title: self.T(x0 + 12, ytop + 1.85, title, TR, ha='left', va='baseline')
        if heading:
            self.T(x0, ytop + 3.6, heading, TR, ha='left')
        return pins

    # ------------------------------------------------------------ структурные/функциональные схемы
    def box(self, x0, y0, x1, y1, text, h=TR, w=SU, dash=None):
        self.R(x0, y0, x1, y1, w=w, dash=dash)
        if text: self.T((x0 + x1) / 2, (y0 + y1) / 2, text, h)

    def link(self, pts, label=None, at=None, ha='center', end=True, start=False, filled=False):
        """Линия связи со стрелкой направления (на конце; start=True — и в начале — двунаправленная).
        label — подпись связи (TV) в точке at."""
        self.L(pts)
        def d_of(a, b):
            return 'r' if b[0] > a[0] else 'l' if b[0] < a[0] else 'u' if b[1] > a[1] else 'd'
        if end: self.arrowhead(pts[-1], d_of(pts[-2], pts[-1]), filled)
        if start: self.arrowhead(pts[0], d_of(pts[1], pts[0]), filled)
        if label and at: self.T(at[0], at[1], label, TV, ha=ha)
```
