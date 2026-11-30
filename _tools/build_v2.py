#!/usr/bin/env python3
"""Вариант 2: каталог внутри текущего сайта npp-konturplus.ru.

Главная — DOM первых блоков текущего сайта (шапка, первый экран, «Основные направления работы»)
из _tools/v2-blocks.src.tpl с исходными стилями Битрикс24 (variant-2/assets/css).
Каталог и страницы изделий собраны на тех же классах темы и с теми же данными, что и в варианте 1.
Запуск: python3 _tools/build_v2.py (или вместе с вариантом 1: python3 _tools/build.py)
"""
import json
import os
import re
import sys

from bs4 import BeautifulSoup

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B  # noqa: E402  данные изделий и иконки из варианта 1

ROOT = B.ROOT
V2 = os.path.join(ROOT, "variant-2")
e = B.e
SRC = open(os.path.join(ROOT, "_tools", "v2-blocks.src.tpl"), encoding="utf-8").read()

# Font Awesome Free 5/6 (CC BY 4.0, fontawesome.com) — вместо коммерческого шрифта FA Pro текущего сайта
SVG_TG = '<svg class="v2-fa" viewBox="0 0 496 512" width="1em" height="1em" aria-hidden="true"><path fill="currentColor" d="M248 8C111 8 0 119 0 256s111 248 248 248 248-111 248-248S385 8 248 8zm121.8 169.9l-40.7 191.8c-3 13.6-11.1 16.9-22.4 10.5l-62-45.7-29.9 28.8c-3.3 3.3-6.1 6.1-12.5 6.1l4.4-63.1 114.9-103.8c5-4.4-1.1-6.9-7.7-2.5l-142 89.4-61.2-19.1c-13.3-4.2-13.6-13.3 2.8-19.7l239.1-92.2c11.1-4 20.8 2.7 17.2 19.5z"/></svg>'
SVG_VK = '<svg class="v2-fa" viewBox="0 0 576 512" width="1.15em" height="1em" aria-hidden="true"><path fill="currentColor" d="M545 117.7c3.7-12.5 0-21.7-17.8-21.7h-58.9c-15 0-21.9 7.9-25.6 16.7 0 0-30 73.1-72.4 120.5-13.7 13.7-20 18.1-27.5 18.1-3.7 0-9.4-4.4-9.4-16.9V117.7c0-15-4.2-21.7-16.6-21.7h-92.6c-9.4 0-15 7-15 13.5 0 14.2 21.2 17.5 23.4 57.5v86.8c0 19-3.4 22.5-10.9 22.5-20 0-68.6-73.4-97.4-157.4-5.8-16.3-11.5-22.9-26.6-22.9H38.8c-16.8 0-20.2 7.9-20.2 16.7 0 15.6 20 93.1 93.1 195.5C160.4 378.1 229 416 291.4 416c37.5 0 42.1-8.4 42.1-22.9 0-66.8-3.4-73.1 15.4-73.1 8.7 0 23.7 4.4 58.7 38.1 40 40 46.6 57.9 69 57.9h58.9c16.8 0 25.3-8.4 20.4-25-11.2-34.9-86.9-106.7-90.3-111.5-8.7-11.2-6.2-16.2 0-26.2.1-.1 72-101.3 79.4-135.6z"/></svg>'
SVG_MAX = '<svg class="v2-fa" viewBox="0 0 512 512" width="1em" height="1em" aria-hidden="true"><circle cx="256" cy="256" r="228" fill="none" stroke="currentColor" stroke-width="40"/><path d="M164 352V160l92 112 92-112v192" fill="none" stroke="currentColor" stroke-width="40" stroke-linejoin="round" stroke-linecap="round"/></svg>'

MENU = [
    ("Главная", "home", "index.html"),
    ("Каталог", "catalog", "catalog.html"),
    ("Наши услуги", "services", "index.html#b1175"),
    ("Продукция", "popup", "Продукция"),
    ("Наше оборудование", "popup", "Наше оборудование"),
    ("Контакты", "contacts", "#contacts"),
]


def as_button(tag):
    """Ссылка-действие → кнопка с теми же классами (внешне без изменений)."""
    tag.name = "button"
    tag["type"] = "button"
    tag.attrs.pop("href", None)
    tag.attrs.pop("target", None)
    if "btn" not in tag.get("class", []):  # у .btn свои стили кнопки
        tag["class"] = tag.get("class", []) + ["v2-btn-reset"]


def blocks(active, prefix):
    """Шапка (b1167), первый экран (b1171), направления (b1175) с правками для демо."""
    soup = BeautifulSoup(SRC, "html.parser")
    head = soup.find(id="b1167")
    # пути к картинкам
    for img in soup.find_all("img"):
        img["src"] = prefix + img["src"]
        if img.get("srcset"):
            img["srcset"] = ", ".join(prefix + p.strip() for p in img["srcset"].split(","))
    for el in soup.find_all(style=True):
        # url() внутри CSS-переменной браузер считает от файла стилей темы (assets/css/), поэтому ../img/
        el["style"] = el["style"].replace("url('assets/img/", "url('../img/")
    # логотип → главная варианта 2
    logo = head.find("a", class_="navbar-brand")
    logo["href"] = prefix + "index.html"
    logo.img["alt"] = "НПП «Контур+»"
    # телефон в шапке открывает заявку (на текущем сайте — форма Битрикс24)
    phone = head.find("a", href="#")
    if phone:
        as_button(phone)
        phone["data-enquiry"] = ""
        phone["data-heading"] = "Заказать звонок"
    # иконки Font Awesome Pro → SVG
    for i in head.find_all("i"):
        cls = " ".join(i.get("class", []))
        repl = SVG_MAX if "fa-circle-m" in cls else SVG_TG if "fa-telegram" in cls else SVG_VK if "fa-vk" in cls else None
        if repl:
            i.replace_with(BeautifulSoup(repl, "html.parser"))
    # меню: добавляем «Каталог»
    ul = head.find("ul", class_="landing-block-node-menu-list")
    tpl_li = ul.find("li")
    li_cls = [c for c in tpl_li.get("class", []) if c != "active"]
    a_cls = tpl_li.a.get("class", [])
    ul.clear()
    for label, kind, target in MENU:
        li = soup.new_tag("li", attrs={"class": li_cls + (["active"] if kind == active else [])})
        if kind == "popup":
            a = soup.new_tag("button", attrs={"class": a_cls + ["v2-btn-reset"], "type": "button", "data-section": target})
        elif kind == "contacts":
            a = soup.new_tag("a", attrs={"class": a_cls, "href": "#contacts"})
        else:
            a = soup.new_tag("a", attrs={"class": a_cls, "href": prefix + target})
        if kind == active:
            a["aria-current"] = "page"
        a.string = label.upper() if label != "Главная" else label
        li.append(a)
        ul.append(li)
    # первый экран: кнопка открывает заявку
    hero = soup.find(id="b1171")
    btn = hero.find("a", class_="landing-block-button")
    as_button(btn)
    btn["data-enquiry"] = ""
    btn["data-heading"] = "Получить консультацию"
    for a in soup.find_all("a", target="_self"):
        del a["target"]
    return {b["id"]: str(b) for b in soup.find_all("div", id=["b1167", "b1171", "b1175"], recursive=False)}


def footer(prefix):
    return f'''<div id="b-footer" class="block-wrapper v2-footer-wrap">
<footer class="landing-block v2-footer g-pt-60 g-pb-30" id="contacts">
  <div class="container">
    <div class="row">
      <div class="col-lg-4 g-mb-40">
        <a href="{prefix}index.html" class="d-inline-block g-mb-20"><img src="{prefix}assets/img/7df44b-logo2_1x.png" width="190" height="63" alt="НПП «Контур+»" class="v2-footer-logo"></a>
        <p class="g-color-white-opacity-0_7 g-font-size-14 mb-0">Производство деталей и узлов для промышленного оборудования, горно-шахтной и специальной техники. Новокузнецк.</p>
      </div>
      <div class="col-lg-4 g-mb-40">
        <h2 class="v2-footer-title text-uppercase g-font-weight-700 g-letter-spacing-1 g-color-white u-heading-v2-8-3--bottom g-brd-white g-font-size-16 g-mb-25">Контакты</h2>
        <ul class="list-unstyled v2-footer-list mb-0">
          <li><i class="icon icon-screen-smartphone g-color-primary"></i><a href="tel:+79234797608">+7 (923) 479-76-08</a></li>
          <li><i class="icon icon-envelope g-color-primary"></i><a href="mailto:npp-contourplus@mail.ru">npp-contourplus@mail.ru</a></li>
          <li><span class="g-color-primary v2-li-ico">{SVG_TG}</span><a href="https://t.me/nppkontur" target="_blank" rel="noopener">t.me/nppkontur</a></li>
          <li><i class="icon icon-clock g-color-primary"></i><span>Пн-Пт: 09.00 -18.00</span></li>
          <li><i class="icon icon-location-pin g-color-primary"></i><span>г. Новокузнецк, ул. Малая, 1</span></li>
        </ul>
      </div>
      <div class="col-lg-4 g-mb-40">
        <h2 class="v2-footer-title text-uppercase g-font-weight-700 g-letter-spacing-1 g-color-white u-heading-v2-8-3--bottom g-brd-white g-font-size-16 g-mb-25">Документы</h2>
        <ul class="list-unstyled v2-footer-list mb-0">
          <li><button class="v2-btn-reset v2-link" type="button" data-section="Коммерческое предложение 2026 года">Коммерческое предложение 2026 года</button></li>
          <li><button class="v2-btn-reset v2-link" type="button" data-section="Реквизиты НПП Контур+">Реквизиты НПП Контур+</button></li>
          <li><button class="v2-btn-reset v2-link" type="button" data-section="Политика обработки персональных данных">Политика обработки персональных данных</button></li>
          <li><button class="v2-btn-reset v2-link" type="button" data-section="Согласие на обработку персональных данных">Согласие на обработку персональных данных</button></li>
        </ul>
      </div>
    </div>
    <div class="v2-footer-bottom">© 2026 НПП «Контур+» · демо: раздел «Каталог» в текущем сайте</div>
  </div>
</footer>
</div>
<nav class="demo-switch" aria-label="Варианты демо-макета">
  <a href="{prefix}../index.html">Все варианты</a><span class="sep" aria-hidden="true"></span>
  <a href="{prefix}../redesign.html">Вариант 1</a>
  <a href="{prefix}index.html" aria-current="true">Вариант 2</a>
</nav>
'''


def dialog(prefix):
    return f'''<dialog class="v2-dialog" data-dialog aria-labelledby="dlg-section-title">
  <button class="v2-dialog-close" type="button" data-close aria-label="Закрыть окно"><svg><use href="#i-close"/></svg></button>
  <div class="v2-dialog-body" data-panel="section" hidden>
    <h2 class="v2-dialog-title" id="dlg-section-title" tabindex="-1" data-section-title>Раздел</h2>
    <p class="v2-dialog-text">Раздел <b data-section-name>«…»</b> остаётся без изменений — как на текущем сайте. В демо-варианте показаны главная страница и новый раздел <a href="{prefix}catalog.html">«Каталог»</a>.</p>
    <div class="v2-dialog-actions">
      <button class="btn g-btn-primary text-uppercase g-btn-size-md g-rounded-20 g-btn-type-solid" type="button" data-to-enquiry>Оставить заявку</button>
      <button class="btn v2-btn-ghost text-uppercase g-btn-size-md g-rounded-20" type="button" data-close>Понятно</button>
    </div>
  </div>
  <div class="v2-dialog-body" data-panel="enquiry" hidden>
    <h2 class="v2-dialog-title" id="dlg-enquiry-title" tabindex="-1" data-enquiry-title>Оставить заявку</h2>
    <p class="v2-dialog-text">Мы всегда готовы ответить на ваши вопросы и предложить оптимальные решения. Заполните форму, и мы свяжемся с вами в ближайшее время.</p>
    <div class="v2-context" data-context hidden>
      <img src="{prefix}assets/img/7df44b-logo2_1x.png" alt="" width="56" height="56" data-context-img hidden>
      <span><small data-context-label>Вы выбрали</small><b data-context-name></b></span>
    </div>
    <form class="v2-form" method="dialog" novalidate autocomplete="off" data-form>
      <div class="field"><label for="v2-name">Имя <span>*</span></label><input class="v2-input" id="v2-name" name="name" type="text" placeholder="Как к вам обращаться" required minlength="2"><p class="v2-error" data-error></p></div>
      <div class="field"><label for="v2-phone">Телефон <span>*</span></label><input class="v2-input" id="v2-phone" name="phone" type="tel" inputmode="tel" placeholder="+7 (___) ___-__-__" required data-phone><p class="v2-error" data-error></p></div>
      <div class="field"><label for="v2-msg">Комментарий</label><textarea class="v2-input" id="v2-msg" name="message" rows="3" placeholder="Количество, техника, желаемый срок"></textarea></div>
      <label class="v2-drop" data-dropzone>
        <input type="file" name="file" accept=".pdf,.dwg,.dxf,.step,.stp,.jpg,.jpeg,.png" aria-label="Прикрепить чертёж или фото">
        <i class="icon icon-paper-clip g-color-primary"></i><b data-file-name>Прикрепить чертёж или фото</b>
      </label>
      <label class="v2-check check"><input type="checkbox" name="consent" required><span>Согласен на обработку персональных данных</span></label>
      <p class="v2-error" data-error-consent></p>
      <button class="btn g-btn-primary text-uppercase g-btn-size-lg g-rounded-20 g-btn-type-solid w-100" type="submit">Отправить заявку</button>
      <p class="v2-demo-note">Демо-форма: данные никуда не отправляются</p>
    </form>
    <div class="v2-success" data-success hidden tabindex="-1">
      <i class="icon icon-check g-color-primary"></i>
      <h3 class="v2-dialog-title">Заявка сформирована</h3>
      <p class="v2-dialog-text">Это демонстрация: в рабочей версии заявка уйдёт менеджеру и в CRM. Сейчас данные не отправлены и не сохранены.</p>
      <button class="btn g-btn-primary text-uppercase g-btn-size-md g-rounded-20 g-btn-type-solid" type="button" data-close>Закрыть</button>
    </div>
  </div>
</dialog>
'''


def page(title, desc, prefix, body, scripts, ld=None):
    css = ["old-site-landing.css", "bootstrap.min.css", "theme.min.css", "template_styles.min.css", "old-site-inline.css", "v2.css"]
    links = "\n".join(f'  <link rel="stylesheet" href="{prefix}assets/css/{c}">' for c in css)
    ld_html = f'\n  <script type="application/ld+json">\n{json.dumps(ld, ensure_ascii=False, indent=2)}\n  </script>' if ld else ""
    js = "\n".join(f'<script src="{s}" defer></script>' for s in scripts)
    return f'''<!doctype html>
<html lang="ru">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{e(title)}</title>
  <meta name="description" content="{e(desc)}">
  <!-- Демо-макет (вариант 2): закрыт от индексации. -->
  <meta name="robots" content="noindex, nofollow">
  <link rel="icon" href="{prefix}../assets/img/favicon.svg" type="image/svg+xml">
{links}
  <script>document.documentElement.classList.add('js');</script>{ld_html}
</head>
<body class="v2">
{B.SPRITE}
<div>
<main class="w-100 landing-public-mode" id="landing-main-content" tabindex="-1">
{body}
</main>
</div>
{dialog(prefix)}
{js}
</body>
</html>
'''


# ---------- карточка изделия в стиле текущего сайта ----------
def card(p, i, base, img_prefix):
    w, h = B.size(p["img"])
    url = f'{base}{p["slug"]}.html'
    stock = (f'<span class="v2-stock is-in"><i class="icon icon-check"></i>В наличии: {p["stock"]} шт.</span>' if p["stock"]
             else f'<span class="v2-stock">Под заказ · {e(p["lead"])}</span>')
    illus = '<span class="v2-badge">Иллюстрация</span>' if p.get("illus") else ""
    return f'''        <div class="col-md-6 col-xl-4 g-mb-30 product-card" data-id="{p["id"]}">
          <article class="v2-card h-100 g-bg-white">
            <a class="v2-card-img" href="{url}" tabindex="-1" aria-hidden="true"><img src="{img_prefix}assets/img/{p["img"]}.webp" alt="" width="{w}" height="{h}" loading="{'eager' if i < 3 else 'lazy'}">{illus}</a>
            <div class="v2-card-body">
              <p class="v2-card-cat text-uppercase g-letter-spacing-1">{e(B.CAT[p["cat"]])}</p>
              <h3 class="v2-card-title text-uppercase g-font-weight-700 g-letter-spacing-1"><a href="{url}">{e(p["name"])}</a></h3>
              <ul class="list-unstyled v2-card-specs">
                <li><span>Материал</span><b>{e(p["material"])}</b></li>
                <li><span>Доставка по РФ</span><b>{B.DELIVERY if p["stock"] else e(p["lead"]) + " + " + B.DELIVERY}</b></li>
              </ul>
              <div class="v2-card-price"><b>{B.price_text(p)}</b><span>/ {B.unit(p)}</span></div>
              {stock}
              <div class="v2-card-actions">
                <button class="btn g-btn-primary text-uppercase g-btn-size-md g-rounded-20 g-btn-type-solid" type="button" data-enquiry="{e(p["name"])} · {p["sku"]}" data-img="{img_prefix}assets/img/{p["img"]}.webp" data-heading="Заказать изделие">Заказать</button>
                <a class="v2-more text-uppercase" href="{url}">Подробнее</a>
              </div>
            </div>
          </article>
        </div>'''


def section_title(title, sub="", mb="g-mb-50"):
    sub_html = f'\n        <div class="landing-block-node-text text-uppercase g-color-white mb-0 text-center g-letter-spacing-1 g-font-size-18"><p>{sub}</p></div>' if sub else ""
    return f'''      <div class="text-uppercase {mb}">
        <h2 class="landing-block-node-title g-letter-spacing-0_5 g-font-weight-700 g-color-white u-heading-v2-8-3--bottom g-brd-white g-mb-20 text-center">{title}</h2>{sub_html}
      </div>'''


def page_hero(title, sub, prefix, crumbs):
    crumbs_html = "".join(
        (f'<li><a href="{href}">{e(name)}</a></li>' if href else f'<li><span aria-current="page">{e(name)}</span></li>') for name, href in crumbs)
    return f'''<div id="b-catalog-hero" class="block-wrapper block-01-big-with-text-2 v2-under-header">
<section class="landing-block landing-block-img u-bg-overlay g-bg-size-cover g-bg-pos-center g-pt-80 g-pb-80 d-flex align-items-center g-bg-image v2-page-hero" style="--bg-url: url('../img/2fcd6a-8baf5f1f_270f_4c08_8493_17cc2831700b22_1x.jpg');--bg-url-2x: url('../img/2fcd6a-8baf5f1f_270f_4c08_8493_17cc2831700b22_1x.jpg');--bg-overlay: hsla(0, 0%, 0%, 0.55);--bg-size: cover;--bg-attachment: scroll;">
  <div class="container text-center g-pos-rel g-z-index-1">
    <nav aria-label="Хлебные крошки"><ol class="v2-crumbs">{crumbs_html}</ol></nav>
    <h1 class="v2-page-title js-animation fadeInUp">{title}</h1>
    <p class="v2-page-sub text-uppercase g-letter-spacing-1">{sub}</p>
  </div>
</section>
</div>'''


def build_home():
    b = blocks("home", "")
    body = "\n".join([b["b1167"], b["b1171"], b["b1175"], footer("")])
    html = page("НПП «Контур+» — возвращаем оборудование в работу", "Изготовление и восстановление деталей и узлов промышленного оборудования. Новокузнецк.", "", body,
                ["../assets/js/main.js", "assets/js/v2.js"])
    open(os.path.join(V2, "index.html"), "w", encoding="utf-8").write(html)


def build_catalog():
    b = blocks("catalog", "")
    tabs = [f'<button class="v2-tab" type="button" data-cat-tab="all" aria-pressed="true">Все позиции <small>{len(B.P)}</small></button>']
    for cid, cname in B.CATS:
        tabs.append(f'<button class="v2-tab" type="button" data-cat-tab="{cid}" aria-pressed="false">{e(cname)} <small>{B.count(lambda p: p["cat"] == cid)}</small></button>')
    fstock = f'<label class="v2-fcheck"><input type="checkbox" name="stock" value="in"><span>Только в наличии</span><small>{B.count(lambda p: p["stock"] > 0)}</small></label>'
    fapps = "".join(f'<label class="v2-fcheck"><input type="checkbox" name="app" value="{a}"><span>{e(n)}</span><small>{B.count(lambda p: a in p["apps"])}</small></label>' for a, n in B.APPS)
    fmets = "".join(f'<label class="v2-fcheck"><input type="checkbox" name="method" value="{m}"><span>{e(n)}</span><small>{B.count(lambda p: m in p["methods"])}</small></label>' for m, n in B.METHODS)
    cards = "\n".join(card(p, i, "catalog/", "../") for i, p in enumerate(B.P))
    data = {"cats": B.CAT, "apps": B.APP, "methods": B.MET,
            "products": [dict(id=p["id"], sku=p["sku"], name=p["name"], cat=p["cat"], apps=p["apps"], methods=p["methods"],
                              price=p["price"], stock=p["stock"], material=p["material"], kw=p.get("kw", []), order=i) for i, p in enumerate(B.P)]}
    main = f'''{page_hero("Каталог продукции", "Изделия собственного производства · цены и остатки на складе · доставка по России 3–5 дней", "",
              [("Главная", "index.html"), ("Каталог продукции", None)])}
<div id="b-catalog" class="block-wrapper">
<section class="landing-block g-pt-80 g-pb-80">
  <div class="container">
{section_title("Готовые изделия", "Выберите позицию и оформите заявку — оплата по счёту, без оплаты на сайте")}
    <div class="v2-tabs" role="group" aria-label="Категории каталога">{''.join(tabs)}</div>
    <div class="row">
      <div class="col-lg-3 g-mb-30">
        <aside class="v2-filters g-bg-white" id="v2-filters" data-filters aria-label="Фильтры каталога">
          <h3 class="v2-filters-title text-uppercase g-font-weight-700 g-letter-spacing-1">Наличие</h3>{fstock}
          <h3 class="v2-filters-title text-uppercase g-font-weight-700 g-letter-spacing-1">Применение</h3>{fapps}
          <h3 class="v2-filters-title text-uppercase g-font-weight-700 g-letter-spacing-1">Способ изготовления</h3>{fmets}
        </aside>
        <div class="v2-filters-cta g-mt-30">
          <p class="text-uppercase g-font-weight-700 g-letter-spacing-1 g-color-white g-mb-10">Нет нужной детали?</p>
          <p class="g-color-white-opacity-0_7 g-font-size-14">Изготовим индивидуальное изделие по вашему чертежу или образцу.</p>
          <button class="btn g-btn-primary text-uppercase g-btn-size-md g-rounded-20 g-btn-type-solid" type="button" data-enquiry data-heading="Индивидуальное изделие по чертежу">Отправить чертёж</button>
        </div>
      </div>
      <div class="col-lg-9">
        <div class="v2-toolbar">
          <div class="v2-search"><i class="icon icon-magnifier"></i><label class="sr-only" for="v2-q">Поиск по каталогу</label><input class="v2-input" id="v2-q" type="search" placeholder="Название детали или артикул" autocomplete="off" data-search><button class="v2-search-clear" type="button" aria-label="Очистить поиск" data-search-clear hidden><svg><use href="#i-close"/></svg></button></div>
          <label class="sr-only" for="v2-sort">Сортировка</label>
          <select class="v2-input v2-select" id="v2-sort" data-sort>
            <option value="default">По умолчанию</option>
            <option value="price-asc">Сначала дешевле</option>
            <option value="price-desc">Сначала дороже</option>
            <option value="name">По названию, А–Я</option>
          </select>
          <button class="btn v2-btn-ghost text-uppercase g-btn-size-md g-rounded-20 v2-filters-toggle" type="button" aria-expanded="false" aria-controls="v2-filters" data-filters-toggle>Фильтры <span data-filters-count></span></button>
        </div>
        <div class="v2-result"><p class="v2-count text-uppercase g-letter-spacing-1" aria-live="polite" data-count>Найдено: <b>{len(B.P)}</b> {B.plural(len(B.P))}</p><div class="v2-chips" data-active-filters></div></div>
        <div class="row products v2-products" data-products>
{cards}
          <div class="col-md-6 col-xl-4 g-mb-30" data-cta-card>
            <article class="v2-card v2-card--cta h-100">
              <div class="v2-card-body">
                <p class="v2-card-cat text-uppercase g-letter-spacing-1">Нет в каталоге?</p>
                <h3 class="v2-card-title text-uppercase g-font-weight-700 g-letter-spacing-1 g-color-white">Индивидуальное изделие по вашему чертежу</h3>
                <p class="g-color-white-opacity-0_8 g-font-size-15">Пришлите чертёж, эскиз или фото изношенной детали — рассчитаем стоимость и срок. Изготовление 10–15 дней.</p>
                <button class="btn g-btn-primary text-uppercase g-btn-size-md g-rounded-20 g-btn-type-solid" type="button" data-enquiry data-heading="Индивидуальное изделие по чертежу">Отправить чертёж</button>
              </div>
            </article>
          </div>
        </div>
        <div class="v2-empty g-bg-white" data-empty hidden>
          <h3 class="v2-card-title text-uppercase g-font-weight-700 g-letter-spacing-1">Ничего не найдено</h3>
          <p>По выбранным условиям позиций нет. Сбросьте фильтры или пришлите чертёж — изготовим нужную деталь.</p>
          <button class="btn v2-btn-dark text-uppercase g-btn-size-md g-rounded-20" type="button" data-reset>Сбросить фильтры</button>
        </div>
      </div>
    </div>
  </div>
</section>
</div>
<script type="application/json" id="catalog-data">{json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")}</script>'''
    body = "\n".join([b["b1167"], main, footer("")])
    html = page("Каталог продукции — НПП «Контур+»", "Каталог изделий НПП «Контур+»: цены и остатки на складе, доставка по России 3–5 дней.", "", body,
                ["../assets/js/main.js", "../assets/js/catalog.js", "assets/js/v2.js"])
    open(os.path.join(V2, "catalog.html"), "w", encoding="utf-8").write(html)


def build_product(p):
    b = blocks("catalog", "../")
    w, h = B.size(p["img"])
    imgs = p.get("imgs", [p["img"]])
    in_stock = p["stock"] > 0
    thumbs = ""
    if len(imgs) > 1:
        thumbs = '<div class="v2-thumbs">' + "".join(
            f'<button type="button" aria-pressed="{"true" if k == 0 else "false"}" data-gallery-src="../../assets/img/{im}.webp" aria-label="Фото {k + 1}"><img src="../../assets/img/{im}.webp" alt="" width="96" height="96" loading="lazy"></button>'
            for k, im in enumerate(imgs)) + "</div>"
    stock_html = (f'<span class="v2-stock is-in v2-stock--lg"><i class="icon icon-check"></i>В наличии на складе: {p["stock"]} шт.</span>' if in_stock
                  else f'<span class="v2-stock v2-stock--lg">Под заказ · изготовление {e(p["lead"])}</span>')
    delivery = (f'<b>{B.DELIVERY}</b>' if in_stock else f'<b>{e(p["lead"])} + {B.DELIVERY}</b>')
    specs = [("Артикул", p["sku"])] + p["specs"] + ([("Материал", p["material"])] if not any(k == "Материал" for k, _ in p["specs"]) else []) + [
        ("Изготовление", " / ".join(B.MET[m] for m in p["methods"])), ("Изготовление партии под заказ", p["lead"]), ("Доставка по России", B.DELIVERY)]
    spec_html = "".join(f"<tr><th>{e(k)}</th><td>{e(v)}</td></tr>" for k, v in specs)
    related = [x for x in B.P if x["cat"] == p["cat"] and x["id"] != p["id"]] + [x for x in B.P if x["cat"] != p["cat"] and x["stock"] > 0]
    related_html = "\n".join(card(x, 9, "", "../../") for x in related[:3])
    order_item = f'{p["name"]} · {p["sku"]} · 1 {B.unit(p)} · {B.price_text(p)}'
    qty_max = p["stock"] if in_stock else 999
    illus = '<span class="v2-badge">Иллюстрация</span>' if p.get("illus") else ""
    main = f'''<div id="b-product" class="block-wrapper v2-under-header">
<section class="landing-block g-pt-40 g-pb-80">
  <div class="container">
    <nav aria-label="Хлебные крошки"><ol class="v2-crumbs v2-crumbs--left">
      <li><a href="../index.html">Главная</a></li><li><a href="../catalog.html">Каталог продукции</a></li><li><a href="../catalog.html?cat={p["cat"]}">{e(B.CAT[p["cat"]])}</a></li><li><span aria-current="page">{e(p["name"])}</span></li>
    </ol></nav>
    <div class="row">
      <div class="col-lg-6 g-mb-30" data-gallery>
        <div class="v2-pd-img g-bg-white js-animation fadeInUp"><img src="../../assets/img/{p["img"]}.webp" alt="{e(p["name"])}" width="{w}" height="{h}" data-gallery-main>{illus}</div>
        {thumbs}
      </div>
      <div class="col-lg-6 g-mb-30">
        <div class="v2-pd g-bg-white js-animation fadeInUp">
          <p class="v2-card-cat text-uppercase g-letter-spacing-1"><a href="../catalog.html?cat={p["cat"]}">{e(B.CAT[p["cat"]])}</a> · Арт. {p["sku"]}</p>
          <h1 class="v2-pd-title text-uppercase g-font-weight-700 g-letter-spacing-1">{e(p["name"])}</h1>
          <p class="v2-pd-desc">{e(p["desc"])}</p>
          <div class="v2-pd-price"><span>Цена за {B.unit(p)}, с НДС</span><b>{B.price_text(p)}</b></div>
          {stock_html}
          <div class="v2-pd-delivery">
            <div class="fast"><i class="icon icon-rocket"></i><span>Доставка по России</span>{delivery}</div>
            <div class="slow"><span>Ожидание оригинала</span><b>90–120 дней</b></div>
          </div>
          <div class="v2-pd-actions" data-order data-name="{e(p["name"])}" data-sku="{p["sku"]}" data-price="{p["price"]}" data-from="{1 if p.get("price_from") else 0}" data-unit="{B.unit(p)}">
            <div class="v2-qty">
              <button type="button" data-qty-dec aria-label="Уменьшить количество">−</button>
              <input type="number" inputmode="numeric" value="1" min="1" max="{qty_max}" aria-label="Количество, {B.unit(p)}" data-qty-input>
              <button type="button" data-qty-inc aria-label="Увеличить количество">+</button>
            </div>
            <button class="btn g-btn-primary text-uppercase g-btn-size-lg g-rounded-20 g-btn-type-solid pd-order" type="button" data-enquiry="{e(order_item)}" data-img="../../assets/img/{p["img"]}.webp" data-heading="Заказать изделие" data-label="Ваш заказ">Заказать · <span data-total>{B.price_text(p)}</span></button>
          </div>
          <p class="v2-qty-note" data-qty-note hidden>На складе {p["stock"]} шт. Нужно больше — изготовим партию за {e(p["lead"])}.</p>
          <button class="btn v2-btn-dark text-uppercase g-btn-size-lg g-rounded-20 w-100" type="button" data-enquiry="{e(p["name"])} · {p["sku"]}" data-label="На основе позиции" data-img="../../assets/img/{p["img"]}.webp" data-heading="Индивидуальное изделие по чертежу">Заказать индивидуальное изделие по чертежу</button>
          <p class="v2-demo-note">Оплата по счёту после подтверждения заявки · цены и остатки в макете демонстрационные</p>
        </div>
      </div>
    </div>
  </div>
</section>
</div>
<div id="b-specs" class="block-wrapper">
<section class="landing-block g-pb-80">
  <div class="container">
{section_title("Характеристики")}
    <div class="row">
      <div class="col-lg-7 g-mb-30"><div class="v2-box g-bg-white h-100"><table class="v2-spec">{spec_html}</table></div></div>
      <div class="col-lg-5 g-mb-30"><div class="v2-box g-bg-white h-100">
        <h3 class="v2-card-title text-uppercase g-font-weight-700 g-letter-spacing-1">Доставка и оплата</h3>
        <ul class="v2-list">
          <li>Со склада в Новокузнецке — доставка по России за {B.DELIVERY}</li>
          <li>Отправка транспортными компаниями до терминала или до двери</li>
          <li>Оплата по счёту для юрлиц и ИП, с НДС</li>
          <li>Документы: счёт-фактура, УПД, паспорт изделия</li>
        </ul>
        <h3 class="v2-card-title text-uppercase g-font-weight-700 g-letter-spacing-1 g-mt-30">Применение</h3>
        <p>{e(", ".join(B.APP[a] for a in p["apps"]))}</p>
      </div></div>
    </div>
  </div>
</section>
</div>
<div id="b-related" class="block-wrapper">
<section class="landing-block g-pb-80">
  <div class="container">
{section_title("Похожие изделия")}
    <div class="row v2-products">
{related_html}
    </div>
  </div>
</section>
</div>'''
    body = "\n".join([b["b1167"], main, footer("../")])
    in_txt = "в наличии" if in_stock else "под заказ"
    html = page(f'{p["name"]} — {B.price_text(p)}, {in_txt} | НПП «Контур+»',
                f'{p["name"]} ({p["sku"]}): {B.price_text(p)} за {B.unit(p)}, {B.stock_text(p).lower()}. Доставка по России {B.DELIVERY}.',
                "../", body, ["../../assets/js/main.js", "../assets/js/v2.js"])
    open(os.path.join(V2, "catalog", p["slug"] + ".html"), "w", encoding="utf-8").write(html)


def main():
    os.makedirs(os.path.join(V2, "catalog"), exist_ok=True)
    build_home()
    build_catalog()
    for p in B.P:
        build_product(p)
    print(f"variant-2: index.html, catalog.html + {len(B.P)} страниц изделий")


if __name__ == "__main__":
    main()
