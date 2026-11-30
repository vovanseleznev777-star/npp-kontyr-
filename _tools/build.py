#!/usr/bin/env python3
"""Сборка каталога демо-макета НПП «Контур+».

Запуск из корня проекта:  python3 _tools/build.py

Берёт общие блоки (иконки, шапку, подвал, окно заявки) из redesign.html,
шаблон каталога из _tools/catalog-main.tpl и данные изделий ниже.
Пишет catalog.html и страницы изделий catalog/<slug>.html.
Цены, остатки и характеристики — демонстрационные.
"""
import html
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://npp-konturplus.ru/"

CATS = [
    ("gsho", "Горно-шахтное оборудование"),
    ("gears", "Шестерни и звёздочки"),
    ("spec", "Спецтехника и грузовики"),
    ("shafts", "Валы, втулки, кольца"),
    ("tooling", "Оснастка и литьё"),
]
APPS = [
    ("conveyors", "Скребковые конвейеры"),
    ("mining", "Карьерная техника"),
    ("trucks", "Грузовики"),
    ("reducers", "Редукторы"),
    ("industrial", "Промышленное оборудование"),
]
METHODS = [
    ("drawing", "По чертежу"),
    ("sample", "По образцу"),
    ("restore", "Восстановление"),
]
CAT, APP, MET = dict(CATS), dict(APPS), dict(METHODS)
DELIVERY = "3–5 дней"

# price — ₽ за единицу с НДС; stock — остаток на складе (0 = под заказ); lead — изготовление под заказ
P = [
    dict(id="kp-1001", slug="derzhatel-tsepi-konveyera-s3", sku="КП-1001", cat="gsho",
         name="Держатель цепи скребкового конвейера С3", img="p-chain-holder",
         apps=["conveyors"], methods=["drawing", "sample"], lead="10–12 дней", price=6850, stock=48,
         material="Сталь 40Х", kw=["с3", "цепь", "конвейер"],
         desc="Держатель тяговой цепи для скребкового конвейера типа С3. Серийная позиция: держим на складе и изготавливаем партиями по чертежу или образцу заказчика.",
         specs=[("Тип конвейера", "С3"), ("Материал", "Сталь 40Х"), ("Обработка", "Фрезерная, токарная"), ("Термообработка", "Улучшение — по требованию"), ("Масса", "2,4 кг")]),
    dict(id="kp-1002", slug="vint-natyazhnoy-s-gaykoy-s3", sku="КП-1002", cat="gsho",
         name="Винт натяжной с гайкой для конвейера С3", img="p-screw-nut",
         apps=["conveyors"], methods=["drawing", "sample"], lead="7–10 дней", price=4200, stock=36,
         material="Сталь 45", kw=["с3", "винт", "гайка", "конвейер"],
         desc="Винт и гайка для скребкового конвейера типа С3, используемого для перемещения сыпучего материала — угля, руды и т. п.",
         specs=[("Тип конвейера", "С3"), ("Материал", "Сталь 45"), ("Комплект", "Винт + гайка"), ("Резьба", "По чертежу заказчика"), ("Масса комплекта", "3,1 кг")]),
    dict(id="kp-1003", slug="zvezdochka-privodnaya", sku="КП-1003", cat="gsho",
         name="Звёздочка приводная тяговой цепи", img="p-sprocket-after", imgs=["p-sprocket-after", "p-sprocket-before"],
         apps=["conveyors", "industrial"], methods=["sample", "restore"], lead="12–15 дней", price=38500, stock=6,
         material="Сталь 40Х", kw=["звездочка", "привод", "цепь"],
         desc="Изготовлена по изношенному образцу: восстановили геометрию зуба и посадочные размеры, сохранили крепёжные отверстия под ступицу. На втором фото — исходная деталь.",
         specs=[("Число зубьев", "21"), ("Материал", "Сталь 40Х"), ("Термообработка", "ТВЧ зубьев"), ("Обработка", "Токарная, фрезерная"), ("Масса", "18 кг")]),
    dict(id="kp-2001", slug="shesterni-tsilindricheskie", sku="КП-2001", cat="gears",
         name="Шестерни цилиндрические прямозубые", img="p-gears-set",
         apps=["reducers", "industrial"], methods=["drawing", "sample"], lead="10–15 дней", price=14900, stock=22,
         material="Сталь 40Х / 45", kw=["шестерня", "зубчатое колесо"],
         desc="Шестерни для редукторов и приводов оборудования. Отдельные позиции и комплекты для ремонта.",
         specs=[("Модуль", "3–6 мм"), ("Материал", "Сталь 40Х / 45"), ("Шпоночный паз", "Есть"), ("Термообработка", "Улучшение, ТВЧ")]),
    dict(id="kp-2002", slug="shesternya-konicheskaya-krugovoy-zub", sku="КП-2002", cat="gears",
         name="Шестерня коническая с круговым зубом", img="p-bevel-spiral",
         apps=["reducers", "mining"], methods=["drawing", "sample"], lead="12–15 дней", price=46700, stock=4,
         material="Сталь 20ХН3А", kw=["шестерня", "коническая", "круговой зуб"],
         desc="Коническая шестерня с круговым зубом для редукторов горной и карьерной техники.",
         specs=[("Тип зуба", "Круговой"), ("Материал", "Сталь 20ХН3А"), ("Термообработка", "Цементация"), ("Контроль", "Цифровой контроль геометрии")]),
    dict(id="kp-2003", slug="venets-konicheskiy", sku="КП-2003", cat="gears",
         name="Венец конический по 3D-скану", img="p-bevel-scan",
         apps=["mining", "trucks"], methods=["sample", "restore"], lead="15–20 дней", price=89000, stock=2,
         material="Сталь 20ХН3А", kw=["венец", "коническая", "3d", "скан"],
         desc="Геометрию сняли 3D-сканером Scanform L5, построили цифровую модель и изготовили новую деталь без исходных чертежей.",
         specs=[("Исходные данные", "Изношенный образец"), ("Оцифровка", "Scanform L5"), ("Материал", "Сталь 20ХН3А"), ("Контроль", "Сравнение с моделью")]),
    dict(id="kp-2004", slug="shesternya-kosozubaya", sku="КП-2004", cat="gears",
         name="Шестерня косозубая крупномодульная", img="i-helical", illus=True,
         apps=["reducers", "industrial"], methods=["drawing"], lead="12–15 дней", price=57300, stock=3,
         material="Сталь 40ХН", kw=["шестерня", "косозубая"],
         desc="Косозубая шестерня для тяжелонагруженных редукторов промышленного оборудования.",
         specs=[("Тип зуба", "Косой"), ("Модуль", "8 мм"), ("Материал", "Сталь 40ХН"), ("Термообработка", "Улучшение, ТВЧ")]),
    dict(id="kp-3001", slug="para-konicheskaya-glavnoy-peredachi", sku="КП-3001", cat="spec",
         name="Пара коническая главной передачи", img="p-bevel-pair",
         apps=["trucks", "mining"], methods=["sample", "restore"], lead="15–20 дней", price=124000, stock=2,
         material="Сталь 20ХН3А", kw=["пара", "главная передача", "мост", "грузовик"],
         desc="Изношенная пара заменена новой, изготовленной по образцу. На фото — деталь до и после.",
         specs=[("Комплект", "Шестерня + венец"), ("Материал", "Сталь 20ХН3А"), ("Термообработка", "Цементация"), ("Изготовление", "По образцу")]),
    dict(id="kp-3002", slug="disk-tormoznoy", sku="КП-3002", cat="spec",
         name="Диск тормозной для карьерной техники", img="i-disc", illus=True,
         apps=["mining", "trucks"], methods=["drawing", "sample"], lead="10–12 дней", price=18600, stock=14,
         material="Чугун / сталь", kw=["тормоз", "диск"],
         desc="Тормозной диск для самосвалов и погрузчиков. Материал и размеры — по чертежу или образцу.",
         specs=[("Материал", "Чугун / сталь"), ("Обработка", "Токарная"), ("Балансировка", "По требованию")]),
    dict(id="kp-3003", slug="val-shesternya-reduktora-hoda", sku="КП-3003", cat="spec",
         name="Вал-шестерня редуктора хода", img="i-shafts", illus=True,
         apps=["mining", "reducers"], methods=["drawing", "sample"], lead="12–15 дней", price=67400, stock=5,
         material="Сталь 40ХН2МА", kw=["вал", "вал-шестерня", "редуктор"],
         desc="Вал-шестерня для редукторов хода экскаваторов и бульдозеров.",
         specs=[("Длина", "До 1600 мм"), ("Материал", "Сталь 40ХН2МА"), ("Термообработка", "ТВЧ")]),
    dict(id="kp-4001", slug="koltsa-opornye", sku="КП-4001", cat="shafts",
         name="Кольца опорные с пазами", img="p-rings",
         apps=["industrial"], methods=["drawing"], lead="7–10 дней", price=5300, stock=60,
         material="Сталь 45", kw=["кольцо", "втулка"],
         desc="Опорные кольца с пазами под шпонку. Токарная и фрезерная обработка по чертежу.",
         specs=[("Диаметр", "До 700 мм"), ("Материал", "Сталь 45"), ("Обработка", "Токарная, фрезерная")]),
    dict(id="kp-4002", slug="vtulka-s-vnutrennim-profilem", sku="КП-4002", cat="shafts",
         name="Втулка с внутренним профилем", img="p-edm-part",
         apps=["industrial", "reducers"], methods=["drawing"], lead="10–15 дней", price=9800, stock=18,
         material="Сталь 40Х", kw=["втулка", "электроэрозия", "профиль"],
         desc="Внутренний профиль вырезан на электроэрозионном станке DK 7745 — без механического воздействия на тонкие стенки.",
         specs=[("Технология", "Электроэрозионная обработка"), ("Оборудование", "DK 7745"), ("Материал", "Сталь 40Х")]),
    dict(id="kp-5001", slug="press-forma-dlya-litya", sku="КП-5001", cat="tooling",
         name="Пресс-форма для литья", img="i-mold", illus=True,
         apps=["industrial"], methods=["drawing"], lead="25–35 дней", price=240000, price_from=True, stock=0,
         material="Инструментальная сталь", kw=["пресс-форма", "оснастка"],
         desc="Технологическая подготовка, изготовление пресс-формы и тестирование готовой продукции. Изготавливается под заказ.",
         specs=[("Этапы", "Подготовка, изготовление, испытания"), ("Материал", "Инструментальная сталь")]),
    dict(id="kp-5002", slug="otlivki-lgm", sku="КП-5002", cat="tooling",
         name="Отливки по газифицируемым моделям", img="i-casting", illus=True,
         apps=["industrial", "mining"], methods=["drawing", "sample"], lead="15–20 дней", price=320, price_from=True, unit="кг", stock=0,
         material="Сталь, чугун, цветные сплавы", kw=["литье", "лгм", "отливка"],
         desc="Точные литые заготовки сложной геометрии без разъёмных форм и стержней — с минимальными припусками на механическую обработку.",
         specs=[("Технология", "ЛГМ"), ("Материалы", "Сталь, чугун, цветные сплавы")]),
]
BY_ID = {p["id"]: p for p in P}

e = html.escape


def size(img):
    if img in ("p-sprocket-after", "p-sprocket-before"):
        return 900, 863
    if img == "i-shafts":
        return 600, 600
    return (800, 1001) if img.startswith("p-") else (710, 443)


def money(v):
    return f"{v:,}".replace(",", " ")


def price_text(p):
    return ("от " if p.get("price_from") else "") + money(p["price"]) + " ₽"


def unit(p):
    return p.get("unit", "шт.")


def plural(n, forms=("позиция", "позиции", "позиций")):
    if n % 10 == 1 and n % 100 != 11:
        return forms[0]
    if 2 <= n % 10 <= 4 and not 12 <= n % 100 <= 14:
        return forms[1]
    return forms[2]


def stock_text(p):
    return f"В наличии: {p['stock']} шт." if p["stock"] else f"Под заказ · {p['lead']}"


def count(pred):
    return sum(1 for p in P if pred(p))


# ---------- общие блоки из redesign.html ----------
def between(s, a, b, include_b=False):
    i = s.index(a)
    j = s.index(b, i)
    return s[i:j + (len(b) if include_b else 0)]


IDX = open(os.path.join(ROOT, "redesign.html"), encoding="utf-8").read()
SPRITE = between(IDX, '<svg width="0" height="0"', "</svg>\n", True)
HEADER = between(IDX, "<!-- ============ Header ============ -->", '<main id="main">')
HEADER = HEADER.replace('class="site-header" data-header', 'class="site-header site-header--solid" data-header')
HEADER = HEADER.replace('<a class="nav-link" href="catalog.html">', '<a class="nav-link" href="catalog.html" aria-current="page">')
HEADER = HEADER.replace('<a class="m-link" href="catalog.html">', '<a class="m-link" href="catalog.html" aria-current="page">')
FOOTER = between(IDX, "<!-- ============ Footer ============ -->", "<!-- ============ Диалог")
FOOTER = FOOTER.replace('<footer class="site-footer">', '<footer class="site-footer" id="contacts">')
DIALOG = between(IDX, "<!-- ============ Диалог", "</dialog>", True)


def rebase(s, prefix):
    """Относительные пути для страниц во вложенной папке."""
    if not prefix:
        return s
    return re.sub(r'((?:href|src|data-img)=")(assets/|redesign\.html|index\.html|catalog\.html|catalog/|variant-2/)', r"\1" + prefix + r"\2", s)


def head(title, desc, prefix, ld):
    return f'''<!doctype html>
<html lang="ru">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
  <title>{e(title)}</title>
  <meta name="description" content="{e(desc)}">
  <!-- Демо-макет: закрыт от индексации. Перед запуском убрать. -->
  <meta name="robots" content="noindex, nofollow">
  <meta name="theme-color" content="#090b0e">
  <link rel="icon" href="{prefix}assets/img/favicon.svg" type="image/svg+xml">
  <link rel="stylesheet" href="{prefix}assets/css/style.css">
  <script>document.documentElement.classList.add('js');</script>
  <script type="application/ld+json">
{json.dumps(ld, ensure_ascii=False, indent=2)}
  </script>
</head>
<body>
<a class="skip-link" href="#main">К содержимому</a>

'''


def shell(title, desc, prefix, ld, main, scripts):
    tail = "\n".join(f'<script src="{prefix}assets/js/{s}" defer></script>' for s in scripts)
    return (head(title, desc, prefix, ld) + SPRITE + "\n"
            + rebase(HEADER, prefix) + main + "\n" + rebase(FOOTER, prefix) + rebase(DIALOG, prefix)
            + "\n" + tail + "\n</body>\n</html>\n")


# ---------- карточка изделия (каталог и «похожие») ----------
def card(p, i, base=""):
    w, h = size(p["img"])
    url = f'{base}{p["slug"]}.html'
    if p["stock"]:
        badges = '<span class="badge badge--stock"><span class="dot" aria-hidden="true"></span>В наличии</span>'
    else:
        badges = '<span class="badge badge--order">Под заказ</span>'
    if p.get("illus"):
        badges += '<span class="badge badge--illus">Иллюстрация</span>'
    return f'''        <article class="product-card cut-sm" data-id="{p["id"]}">
          <div class="product-media">
            <img src="{{IMG}}assets/img/{p["img"]}.webp" alt="{e(p["name"])}" width="{w}" height="{h}" loading="{'eager' if i < 3 else 'lazy'}">
            <span class="badges">{badges}</span>
            <span class="quick" aria-hidden="true">Подробнее <svg width="14" height="14"><use href="#i-arrow"/></svg></span>
          </div>
          <div class="product-body">
            <p class="product-cat">{e(CAT[p["cat"]])}</p>
            <h3 class="product-title"><a href="{url}">{e(p["name"])}</a></h3>
            <dl class="product-specs">
              <div><dt>Материал</dt><dd>{e(p["material"])}</dd></div>
              <div><dt>Доставка по РФ</dt><dd>{DELIVERY if p["stock"] else e(p["lead"]) + " + " + DELIVERY}</dd></div>
            </dl>
            <div class="product-buy">
              <p class="product-price"><b>{price_text(p)}</b><span>/ {unit(p)}</span></p>
              <p class="product-stock{' is-in' if p['stock'] else ''}">{e(stock_text(p))}</p>
            </div>
            <div class="product-foot">
              <button class="btn btn--primary btn--sm" type="button" data-enquiry="{e(p["name"])} · {p["sku"]}" data-img="{{IMG}}assets/img/{p["img"]}.webp" data-heading="Заказать изделие">Заказать</button>
              <a class="icon-btn icon-btn--sm" href="{url}" aria-label="Подробнее: {e(p["name"])}"><svg><use href="#i-arrow"/></svg></a>
            </div>
          </div>
        </article>'''


# ---------- catalog.html ----------
def build_catalog():
    main = open(os.path.join(ROOT, "_tools", "catalog-main.tpl"), encoding="utf-8").read()

    def inject(src, marker, content):
        a, b = f"<!--{marker}:START-->", f"<!--{marker}:END-->"
        i, j = src.index(a) + len(a), src.index(b)
        return src[:i] + "\n" + content + "\n" + src[j:]

    tabs = [f'<button class="cat-tab" type="button" data-cat-tab="all" aria-pressed="true">Все позиции <small>{len(P):02d}</small></button>']
    for cid, cname in CATS:
        tabs.append(f'<button class="cat-tab" type="button" data-cat-tab="{cid}" aria-pressed="false">{e(cname)} <small>{count(lambda p: p["cat"] == cid):02d}</small></button>')
    stock = [f'<label class="fcheck"><span><input type="checkbox" name="stock" value="in">Только в наличии</span><small>{count(lambda p: p["stock"] > 0):02d}</small></label>']
    apps = [f'<label class="fcheck"><span><input type="checkbox" name="app" value="{a}">{e(n)}</span><small>{count(lambda p: a in p["apps"]):02d}</small></label>' for a, n in APPS]
    mets = [f'<label class="fcheck"><span><input type="checkbox" name="method" value="{m}">{e(n)}</span><small>{count(lambda p: m in p["methods"]):02d}</small></label>' for m, n in METHODS]
    data = {
        "cats": CAT, "apps": APP, "methods": MET,
        "products": [dict(id=p["id"], sku=p["sku"], name=p["name"], cat=p["cat"], apps=p["apps"], methods=p["methods"],
                          price=p["price"], stock=p["stock"], material=p["material"], kw=p.get("kw", []), order=i)
                     for i, p in enumerate(P)],
    }
    main = inject(main, "TABS", "\n".join("        " + t for t in tabs))
    main = inject(main, "STOCK", "\n".join("              " + t for t in stock))
    main = inject(main, "APPS", "\n".join("              " + t for t in apps))
    main = inject(main, "METHODS", "\n".join("              " + t for t in mets))
    main = inject(main, "CARDS", "\n".join(card(p, i, "catalog/").replace("{IMG}", "") for i, p in enumerate(P)))
    main = inject(main, "COUNT", f"<b>{len(P)}</b> {plural(len(P))}")
    main += '\n<script type="application/json" id="catalog-data">' + json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/") + "</script>\n"
    ld = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Главная", "item": SITE},
        {"@type": "ListItem", "position": 2, "name": "Каталог продукции", "item": SITE + "catalog/"}]}
    out = shell("Каталог запчастей для спецтехники и горно-шахтного оборудования — НПП «Контур+»",
                "Каталог изделий собственного производства: запчасти для скребковых конвейеров, шестерни, звёздочки, валы, втулки, оснастка. Цены и остатки на складе, доставка по России 3–5 дней.",
                "", ld, main, ["main.js", "catalog.js"])
    open(os.path.join(ROOT, "catalog.html"), "w", encoding="utf-8").write(out)


# ---------- catalog/<slug>.html ----------
def product_page(p):
    w, h = size(p["img"])
    imgs = p.get("imgs", [p["img"]])
    in_stock = p["stock"] > 0
    order_item = f'{p["name"]} · {p["sku"]} · 1 {unit(p)} · {price_text(p)}'
    thumbs = ""
    if len(imgs) > 1:
        thumbs = '<div class="pd-thumbs">' + "".join(
            f'<button type="button" aria-pressed="{"true" if k == 0 else "false"}" data-gallery-src="../assets/img/{im}.webp" aria-label="Фото {k + 1}">'
            f'<img src="../assets/img/{im}.webp" alt="" width="120" height="120" loading="lazy"></button>' for k, im in enumerate(imgs)) + "</div>"
    badges = '<span class="badge badge--illus">Иллюстрация</span>' if p.get("illus") else ""
    if in_stock:
        fill = min(100, round(p["stock"] / 60 * 100)) or 4
        stock_html = f'''<div class="pd-stock is-in">
                <small>Склад в Новокузнецке</small>
                <b><span class="dot" aria-hidden="true"></span>В наличии: {p["stock"]} шт.</b>
                <span class="meter" aria-hidden="true"><span style="--fill:{fill}%"></span></span>
              </div>'''
        delivery = f'''<div class="fast"><svg aria-hidden="true"><use href="#i-truck"/></svg><span><small>Доставка по России</small><b>{DELIVERY}</b></span></div>'''
    else:
        stock_html = f'''<div class="pd-stock">
                <small>Склад в Новокузнецке</small>
                <b>Под заказ</b>
                <span class="pd-stock-note">Изготовление {e(p["lead"])}</span>
              </div>'''
        delivery = f'''<div class="fast"><svg aria-hidden="true"><use href="#i-truck"/></svg><span><small>Изготовление + доставка</small><b>{e(p["lead"])} + {DELIVERY}</b></span></div>'''
    specs = p["specs"] + [("Материал", p["material"])] if not any(k == "Материал" for k, _ in p["specs"]) else p["specs"]
    specs = [("Артикул", p["sku"])] + specs + [
        ("Изготовление", " / ".join(MET[m] for m in p["methods"])),
        ("Изготовление партии под заказ", p["lead"]),
        ("Доставка по России", DELIVERY),
    ]
    spec_html = "".join(f"<dt>{e(k)}</dt><dd>{e(v)}</dd>" for k, v in specs)
    apps_html = "".join(f'<li class="chip chip--light">{e(APP[a])}</li>' for a in p["apps"])
    # похожие: сначала из той же категории, затем остальные
    related = [x for x in P if x["cat"] == p["cat"] and x["id"] != p["id"]]
    related += [x for x in P if x["cat"] != p["cat"] and x["stock"] > 0]
    related = related[:3]
    related_html = "\n".join(card(x, 9, "").replace("{IMG}", "../") for x in related)
    qty_max = p["stock"] if in_stock else 999

    main = f'''<main id="main">
  <section class="pd-hero">
    <div class="container">
      <nav aria-label="Хлебные крошки">
        <ol class="crumbs" data-anim-in style="--d:0">
          <li><a href="../redesign.html">Главная</a></li>
          <li><a href="../catalog.html">Каталог продукции</a></li>
          <li><a href="../catalog.html?cat={p["cat"]}">{e(CAT[p["cat"]])}</a></li>
          <li><span aria-current="page">{e(p["name"])}</span></li>
        </ol>
      </nav>
      <div class="pd">
        <div class="pd-gallery" data-gallery>
          <div class="pd-main cut" data-anim-in style="--d:60">
            <img src="../assets/img/{p["img"]}.webp" alt="{e(p["name"])}" width="{w}" height="{h}" fetchpriority="high" data-gallery-main>
            <span class="badges">{badges}</span>
          </div>
          {thumbs}
        </div>
        <div class="pd-info">
          <p class="pd-meta" data-anim-in style="--d:100"><a class="cat" href="../catalog.html?cat={p["cat"]}">{e(CAT[p["cat"]])}</a><span>Арт. {p["sku"]}</span></p>
          <h1 class="h1 pd-title">
            <span class="line-mask" data-anim-rise style="--d:140"><span>{e(p["name"])}</span></span>
          </h1>
          <p class="pd-lead" data-anim-in style="--d:240">{e(p["desc"])}</p>
          <div class="pd-buy cut" data-anim-in style="--d:320">
            <div class="pd-price-row">
              <div class="pd-price"><small>Цена за {unit(p)}, с НДС</small><b>{price_text(p)}</b></div>
              {stock_html}
            </div>
            <div class="pd-delivery">
              {delivery}
              <div class="slow"><span><small>Ожидание оригинала</small><b>90–120 дней</b></span></div>
            </div>
            <div class="pd-actions" data-order data-name="{e(p["name"])}" data-sku="{p["sku"]}" data-price="{p["price"]}" data-from="{1 if p.get("price_from") else 0}" data-unit="{unit(p)}">
              <div class="qty">
                <button type="button" data-qty-dec aria-label="Уменьшить количество"><svg aria-hidden="true" viewBox="0 0 24 24"><path d="M6 12h12" stroke="currentColor" stroke-width="2"/></svg></button>
                <input type="number" inputmode="numeric" value="1" min="1" max="{qty_max}" aria-label="Количество, {unit(p)}" data-qty-input>
                <button type="button" data-qty-inc aria-label="Увеличить количество"><svg aria-hidden="true" viewBox="0 0 24 24"><path d="M6 12h12M12 6v12" stroke="currentColor" stroke-width="2"/></svg></button>
              </div>
              <button class="btn btn--primary pd-order" type="button" data-enquiry="{e(order_item)}" data-img="../assets/img/{p["img"]}.webp" data-heading="Заказать изделие" data-label="Ваш заказ">Заказать<span class="pd-total" data-total>{price_text(p)}</span></button>
            </div>
            <p class="pd-qty-note" data-qty-note hidden>На складе {p["stock"]} шт. Нужно больше — изготовим партию за {e(p["lead"])}.</p>
            <button class="btn btn--ghost btn--block" type="button" data-enquiry="{e(p["name"])} · {p["sku"]}" data-label="На основе позиции" data-img="../assets/img/{p["img"]}.webp" data-heading="Индивидуальное изделие по чертежу"><svg width="16" height="16" aria-hidden="true"><use href="#i-drawing-s"/></svg>Заказать индивидуальное изделие по чертежу</button>
            <p class="pd-note">Оплата по счёту после подтверждения заявки · цены и остатки в макете демонстрационные</p>
          </div>
          <ul class="pd-trust" data-anim-in style="--d:420">
            <li><svg aria-hidden="true"><use href="#i-check"/></svg>Прямой производитель</li>
            <li><svg aria-hidden="true"><use href="#i-check"/></svg>Гарантия на изделия</li>
            <li><svg aria-hidden="true"><use href="#i-check"/></svg>Контроль геометрии</li>
          </ul>
        </div>
      </div>
    </div>
  </section>

  <section class="section section--paper" aria-labelledby="specs-title">
    <div class="container pd-details">
      <div data-reveal>
        <h2 class="h2 pd-h2" id="specs-title">Характеристики</h2>
        <dl class="spec spec--paper">{spec_html}</dl>
      </div>
      <div class="pd-side" data-reveal style="--i:1">
        <h2 class="h2 pd-h2">Описание</h2>
        <p>{e(p["desc"])}</p>
        <p>Изделие произведено на собственном оборудовании НПП «Контур+» в Новокузнецке. Если нужен другой размер, материал или термообработка — изготовим индивидуальное изделие по вашему чертежу или образцу.</p>
        <h3 class="h4">Применение</h3>
        <ul class="chips-row">{apps_html}</ul>
        <h3 class="h4">Доставка и оплата</h3>
        <ul class="check-list">
          <li>Со склада в Новокузнецке — доставка по России за {DELIVERY}</li>
          <li>Отправка транспортными компаниями до терминала или до двери</li>
          <li>Оплата по счёту для юрлиц и ИП, с НДС</li>
          <li>Документы: счёт-фактура, УПД, паспорт изделия</li>
        </ul>
      </div>
    </div>
  </section>

  <section class="section" aria-labelledby="related-title">
    <div class="container">
      <div class="section-head section-head--split">
        <div class="section-head" style="margin:0">
          <p class="eyebrow" data-reveal>Каталог</p>
          <h2 class="h2" id="related-title" data-reveal style="--i:1">Похожие <span class="hl">изделия</span></h2>
        </div>
        <a class="link-arrow" href="../catalog.html" data-reveal style="--i:2;justify-self:start">Весь каталог <svg class="arr" width="16" height="16"><use href="#i-arrow"/></svg></a>
      </div>
      <div class="products products--related">
{related_html}
      </div>
    </div>
  </section>

  <section class="pd-cta" aria-labelledby="custom-title">
    <div class="container">
      <div class="services-foot cut" data-reveal>
        <div style="display:grid;gap:10px">
          <p class="eyebrow">Индивидуальный заказ</p>
          <p class="h3" id="custom-title" style="max-width:40ch">Нужен другой размер или материал? Изготовим изделие по вашему чертежу за 10–15 дней</p>
        </div>
        <button class="btn btn--primary" type="button" data-enquiry="{e(p["name"])} · {p["sku"]}" data-label="На основе позиции" data-img="../assets/img/{p["img"]}.webp" data-heading="Индивидуальное изделие по чертежу">Заказать по чертежу <svg class="arr" width="16" height="16"><use href="#i-arrow"/></svg></button>
      </div>
    </div>
  </section>
</main>
'''
    offer = {"@type": "Offer", "priceCurrency": "RUB", "price": str(p["price"]),
             "availability": "https://schema.org/InStock" if in_stock else "https://schema.org/PreOrder",
             "url": f'{SITE}catalog/{p["slug"]}/'}
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "Product", "name": p["name"], "sku": p["sku"], "description": p["desc"],
         "image": f'{SITE}assets/img/{p["img"]}.webp', "brand": {"@type": "Brand", "name": "НПП «Контур+»"},
         "category": CAT[p["cat"]], "offers": offer},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Главная", "item": SITE},
            {"@type": "ListItem", "position": 2, "name": "Каталог продукции", "item": SITE + "catalog/"},
            {"@type": "ListItem", "position": 3, "name": CAT[p["cat"]], "item": f'{SITE}catalog/{p["cat"]}/'},
            {"@type": "ListItem", "position": 4, "name": p["name"]}]}]}
    title = f'{p["name"]} — цена {price_text(p)}, {"в наличии" if in_stock else "под заказ"} | НПП «Контур+»'
    desc = f'{p["name"]} ({p["sku"]}) от производителя: {price_text(p)} за {unit(p)}, {stock_text(p).lower()}. Доставка по России {DELIVERY}. Изготовление по чертежу.'
    out = shell(title, desc, "../", ld, main, ["main.js"])
    open(os.path.join(ROOT, "catalog", p["slug"] + ".html"), "w", encoding="utf-8").write(out)


if __name__ == "__main__":
    os.makedirs(os.path.join(ROOT, "catalog"), exist_ok=True)
    build_catalog()
    for p in P:
        product_page(p)
    print(f"catalog.html + {len(P)} страниц изделий в catalog/")
    import build_v2  # вариант 2 использует те же данные изделий
    build_v2.main()
