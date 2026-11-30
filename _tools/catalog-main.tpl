<main id="main">
  <!-- ============ Шапка раздела ============ -->
  <section class="page-hero" aria-labelledby="page-title">
    <div class="page-hero-bg" aria-hidden="true"><img src="assets/img/h-banner.webp" alt="" width="1536" height="469" fetchpriority="high"></div>
    <div class="container">
      <nav aria-label="Хлебные крошки">
        <ol class="crumbs" data-anim-in style="--d:0">
          <li><a href="redesign.html">Главная</a></li>
          <li><span aria-current="page">Каталог продукции</span></li>
        </ol>
      </nav>
      <div class="page-hero-grid">
        <div>
          <p class="eyebrow" data-anim-in style="--d:60">Каталог продукции</p>
          <h1 class="h1" id="page-title">
            <span class="line-mask" data-anim-rise style="--d:120"><span>Каталог запчастей</span></span>
            <span class="line-mask" data-anim-rise style="--d:200"><span class="hl">и готовых изделий</span></span>
          </h1>
          <div class="value-chips" data-anim-in style="--d:380">
            <span class="chip"><svg><use href="#i-truck"/></svg>Доставка по России 3–5 дней</span>
            <span class="chip"><svg><use href="#i-clock"/></svg>Цены и остатки на складе</span>
            <span class="chip"><svg><use href="#i-drawing-s"/></svg>Индивидуально — по чертежу</span>
          </div>
        </div>
        <div class="page-hero-side" data-anim-in style="--d:300">
          <p>Изделия собственного производства для горно-шахтного оборудования, спецтехники, грузовиков и промышленных редукторов. Цены и остатки на складе — в каждой карточке, доставка со склада в Новокузнецке по всей России за 3–5 дней.</p>
          <div class="cover-actions">
            <button class="btn btn--primary" type="button" data-enquiry data-heading="Изготовить по чертежу">Нет нужной детали? Отправить чертёж <svg class="arr" width="16" height="16"><use href="#i-arrow"/></svg></button>
          </div>
          <p class="form-note">Цены, остатки и характеристики в макете — демонстрационные</p>
        </div>
      </div>
    </div>
  </section>

  <!-- ============ Каталог ============ -->
  <section class="catalog-section" aria-labelledby="catalog-list-title">
    <div class="container">
      <h2 class="sr-only" id="catalog-list-title">Позиции каталога</h2>
      <div class="cat-tabs" role="group" aria-label="Категории каталога" data-cat-tabs>
<!--TABS:START--><!--TABS:END-->
      </div>

      <div class="catalog-layout">
        <aside class="filters" id="filters" data-filters aria-label="Фильтры каталога">
          <div class="filter-group">
            <h3>Наличие</h3>
            <div class="filter-list">
<!--STOCK:START--><!--STOCK:END-->
            </div>
          </div>
          <div class="filter-group">
            <h3>Применение</h3>
            <div class="filter-list">
<!--APPS:START--><!--APPS:END-->
            </div>
          </div>
          <div class="filter-group">
            <h3>Способ изготовления</h3>
            <div class="filter-list">
<!--METHODS:START--><!--METHODS:END-->
            </div>
          </div>
          <div class="filters-cta cut">
            <p class="h4">Не нашли деталь?</p>
            <p>Изготовим по чертежу, образцу или фото изношенной детали за 10–15 дней.</p>
            <button class="btn btn--primary btn--sm" type="button" data-enquiry data-heading="Изготовить по чертежу">Отправить чертёж</button>
          </div>
        </aside>

        <div class="catalog-main">
          <div class="toolbar">
            <div class="search">
              <svg aria-hidden="true"><use href="#i-search"/></svg>
              <label class="sr-only" for="catalog-search">Поиск по каталогу</label>
              <input class="input" id="catalog-search" type="search" placeholder="Название детали или артикул" autocomplete="off" data-search>
              <button class="search-clear" type="button" aria-label="Очистить поиск" data-search-clear hidden><svg><use href="#i-close"/></svg></button>
            </div>
            <div class="sort">
              <label class="sr-only" for="catalog-sort">Сортировка</label>
              <select class="select input" id="catalog-sort" data-sort>
                <option value="default">По умолчанию</option>
                <option value="price-asc">Сначала дешевле</option>
                <option value="price-desc">Сначала дороже</option>
                <option value="name">По названию, А–Я</option>
              </select>
            </div>
            <button class="btn btn--ghost btn--sm filters-toggle" type="button" aria-expanded="false" aria-controls="filters" data-filters-toggle><svg width="16" height="16"><use href="#i-filter"/></svg>Фильтры <span data-filters-count></span></button>
          </div>

          <div class="result-bar">
            <p class="result-count" aria-live="polite" data-count>Найдено: <!--COUNT:START--><!--COUNT:END--></p>
            <div class="active-filters" data-active-filters></div>
          </div>

          <div class="products" data-products>
<!--CARDS:START--><!--CARDS:END-->
            <aside class="product-card product-card--cta cut-sm" data-cta-card>
              <div style="display:grid;gap:14px">
                <p class="eyebrow" style="color:rgba(238,241,244,.8)">Нет в каталоге?</p>
                <p class="h3">Индивидуальное изделие по вашему чертежу</p>
                <p>Пришлите чертёж, эскиз или фото изношенной детали — рассчитаем стоимость и срок.</p>
                <ul class="check-list">
                  <li>По образцу — без документации</li>
                  <li>От одной детали</li>
                  <li>Срок 10–15 дней</li>
                </ul>
              </div>
              <button class="btn btn--primary" type="button" data-enquiry data-heading="Изготовить по чертежу">Отправить чертёж <svg class="arr" width="16" height="16"><use href="#i-arrow"/></svg></button>
            </aside>
          </div>

          <div class="empty" data-empty hidden>
            <svg aria-hidden="true"><use href="#i-search"/></svg>
            <p class="h3">Ничего не найдено</p>
            <p>По выбранным условиям позиций нет. Сбросьте фильтры — или пришлите чертёж, и мы изготовим нужную деталь.</p>
            <div class="cover-actions" style="justify-content:center">
              <button class="btn btn--ghost btn--sm" type="button" data-reset>Сбросить фильтры</button>
              <button class="btn btn--primary btn--sm" type="button" data-enquiry data-heading="Изготовить по чертежу">Отправить чертёж</button>
            </div>
          </div>
        </div>
      </div>
    </div>
  </section>

  <!-- ============ Как заказать + SEO-текст ============ -->
  <section class="section section--paper" id="how" aria-labelledby="how-title">
    <div class="container">
      <div class="section-head section-head--split">
        <div class="section-head" style="margin:0">
          <p class="eyebrow" data-reveal>Как заказать деталь из каталога</p>
          <h2 class="h2" id="how-title" data-reveal style="--i:1">Заказ через заявку — <span class="hl">без оплаты на сайте</span></h2>
        </div>
        <p class="lead" data-reveal style="--i:2">Цены указаны за штуку с НДС. Итоговую сумму и доставку фиксируем в счёте после подтверждения заявки — платить на сайте не нужно.</p>
      </div>
      <ol class="order-steps">
        <li class="order-step cut" data-reveal><span class="num">/01</span><h3 class="h3">Выберите изделие</h3><p>Цена и остаток на складе указаны в карточке. Нажмите «Заказать» и укажите количество.</p></li>
        <li class="order-step cut" data-reveal style="--i:1"><span class="num">/02</span><h3 class="h3">Получите счёт</h3><p>Менеджер подтвердит наличие, рассчитает доставку и выставит счёт.</p></li>
        <li class="order-step cut" data-reveal style="--i:2"><span class="num">/03</span><h3 class="h3">Доставка 3–5 дней</h3><p>Отгружаем со склада в Новокузнецке и доставляем в любой регион России.</p></li>
      </ol>

      <div class="seo-text">
        <div class="section-head" style="margin:0">
          <p class="eyebrow" data-reveal>О каталоге</p>
          <h2 class="h2" data-reveal style="--i:1;font-size:clamp(24px,2.6vw,38px)">Запчасти для спецтехники и горно-шахтного оборудования</h2>
        </div>
        <div class="cols" data-reveal style="--i:2">
          <h3>Прямой производитель</h3>
          <p>НПП «Контур+» — прямой производитель деталей и узлов для спецтехники, горно-шахтного и промышленного оборудования. В каталоге — изделия, которые мы выпускаем серийно и держим на складе: детали скребковых конвейеров, шестерни, звёздочки, валы, втулки, а также оснастка и отливки под заказ.</p>
          <p>Если нужной детали нет в списке, изготовим её по чертежу, эскизу или образцу. Когда документации нет, снимаем геометрию 3D-сканером и восстанавливаем размеры изношенной детали.</p>
          <h3>Сроки вместо ожидания</h3>
          <p>Оригинальные запчасти к импортной технике сегодня поставляются 3–4 месяца. Изделия со склада мы доставляем по России за 3–5 дней, а новую деталь по чертежу изготавливаем за 10–15 дней — техника возвращается в работу, не дожидаясь поставок от производителя.</p>
          <h3>Технологии</h3>
          <p>Токарная обработка деталей диаметром до 700 мм и длиной до 1600 мм, фрезерная обработка на универсальных станках и ЧПУ, электроэрозионная обработка на станках DK 77, литьё по газифицируемым моделям, 3D-сканирование и цифровой контроль геометрии.</p>
        </div>
      </div>
    </div>
  </section>

  <!-- ============ Заявка ============ -->
  <section class="section request" id="request" aria-labelledby="request-title">
    <div class="request-bg" aria-hidden="true"><img src="assets/img/h-abstract.webp" alt="" width="1536" height="1024" loading="lazy"></div>
    <div class="container request-grid">
      <div class="request-copy">
        <p class="eyebrow" data-reveal>Подбор детали</p>
        <h2 class="h2" id="request-title" data-reveal style="--i:1">Не нашли нужную позицию? <span class="hl">Изготовим</span></h2>
        <p class="lead" data-reveal style="--i:2">Пришлите чертёж, фото или опишите деталь — оценим технологию, стоимость и срок изготовления.</p>
        <ul class="request-points">
          <li data-reveal style="--i:3"><span>/01</span><span>Подойдёт любой формат: чертёж, эскиз, 3D-модель или фото</span></li>
          <li data-reveal style="--i:4"><span>/02</span><span>Менеджер свяжется с вами и уточнит детали задачи</span></li>
          <li data-reveal style="--i:5"><span>/03</span><span>Стоимость и срок согласовываем до запуска производства</span></li>
        </ul>
      </div>
      <div class="form-card cut" data-reveal style="--i:2">
        <form class="form" method="dialog" novalidate autocomplete="off" data-form>
          <div class="form-row">
            <div class="field"><label for="f-name">Имя <span class="req">*</span></label><input class="input" id="f-name" name="name" type="text" placeholder="Как к вам обращаться" required minlength="2"><p class="field-error" data-error></p></div>
            <div class="field"><label for="f-phone">Телефон <span class="req">*</span></label><input class="input" id="f-phone" name="phone" type="tel" inputmode="tel" placeholder="+7 (___) ___-__-__" required data-phone><p class="field-error" data-error></p></div>
          </div>
          <div class="field"><label for="f-email">Email</label><input class="input" id="f-email" name="email" type="email" placeholder="Для отправки расчёта"><p class="field-error" data-error></p></div>
          <div class="field"><label for="f-msg">Что нужно изготовить</label><textarea class="textarea" id="f-msg" name="message" placeholder="Деталь, количество, техника, желаемый срок"></textarea></div>
          <label class="dropzone" data-dropzone>
            <input type="file" name="file" accept=".pdf,.dwg,.dxf,.step,.stp,.jpg,.jpeg,.png" aria-label="Прикрепить чертёж или фото">
            <svg><use href="#i-upload"/></svg>
            <span><b data-file-name>Прикрепить чертёж или фото</b><span>PDF, DWG, DXF, STEP, JPG — до 20 МБ</span></span>
          </label>
          <label class="check"><input type="checkbox" name="consent" required><span>Согласен на обработку персональных данных в соответствии с политикой конфиденциальности</span></label>
          <p class="field-error" data-error-consent></p>
          <button class="btn btn--primary btn--block" type="submit">Получить расчёт <svg class="arr" width="16" height="16"><use href="#i-arrow"/></svg></button>
          <p class="form-note">Демо-форма: данные никуда не отправляются</p>
        </form>
        <div class="form-success" data-success hidden tabindex="-1">
          <span class="ok"><svg><use href="#i-check"/></svg></span>
          <p class="h3">Заявка сформирована</p>
          <p>Это демонстрация: в рабочей версии заявка уйдёт менеджеру и в CRM. Сейчас данные не отправлены и не сохранены.</p>
          <button class="btn btn--ghost btn--sm" type="button" data-form-again>Заполнить ещё раз</button>
        </div>
      </div>
    </div>
  </section>
</main>
