#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Генератор страниц компании, блога, контактов ms-bottrade.ru"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from generate import page, faq_html, links_hub, features_html, steps_html, BASE, NAV, FOOTER, ORG_SCHEMA

def write_file(filename, content):
    path = os.path.join(BASE, filename)
    with open(path, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f'✓ {filename}')

# ══════════════════════════════════════════════
# О КОМПАНИИ
# ══════════════════════════════════════════════
page(
    filename='o-kompanii.html',
    title='О компании МС-Трейд — контрактный розлив напитков',
    desc='МС-Трейд — производственная компания по контрактному розливу безалкогольных напитков в Пушкино, МО. Сертификаты ISO, HACCP. «Мастерство в каждой капле».',
    canonical='https://www.ms-bottrade.ru/o-kompanii/',
    og_image='https://www.ms-bottrade.ru/wp-content/uploads/og-about.jpg',
    active_section='company',
    breadcrumb_items=[
        ('Главная','https://www.ms-bottrade.ru/'),
        ('О компании','https://www.ms-bottrade.ru/o-kompanii/'),
    ],
    schema_extra='',
    hero_badge='«Мастерство в каждой капле»',
    h1='О компании <em>МС-Трейд</em> — контрактный розлив напитков',
    hero_desc='МС-Трейд — производственная компания в Пушкино (Московская область), специализирующаяся на контрактном розливе безалкогольных напитков под брендами заказчиков.',
    hero_stats=[('ISO','Сертификат качества'),('HACCP','Пищевая безопасность'),('3 вида','Тары'),('вся Россия','Доставка')],
    body_html=f"""
  <section class="section" aria-labelledby="about-title">
    <div class="container">
      <header class="section-header">
        <h2 class="section-title" id="about-title">МС-Трейд — производство напитков под ключ</h2>
        <p class="section-lead">Мы помогаем брендам запускать напитки без вложений в собственное производство.</p>
      </header>
      <div style="display:grid;grid-template-columns:1fr 1fr;gap:48px;align-items:start;">
        <div>
          <p style="color:var(--color-text-muted);font-size:16px;line-height:1.75;margin-bottom:16px;">
            Компания МС-Трейд — это современное производственное предприятие в городе Пушкино Московской области.
            Мы специализируемся на контрактном розливе безалкогольных напитков под брендами наших клиентов.
          </p>
          <p style="color:var(--color-text-muted);font-size:16px;line-height:1.75;margin-bottom:16px;">
            Наш слоган — <strong style="color:var(--color-white);">«Мастерство в каждой капле»</strong>.
            Это отражает наш подход к производству: тщательный контроль качества на каждом этапе,
            от разработки рецептуры до финальной упаковки готового продукта.
          </p>
          <p style="color:var(--color-text-muted);font-size:16px;line-height:1.75;">
            Производство сертифицировано по международным стандартам ISO и HACCP.
            Мы работаем со стартапами, оптовыми компаниями, сетевыми ретейлерами
            и производителями напитков по всей России.
          </p>
        </div>
        <div style="display:grid;grid-template-columns:1fr 1fr;gap:16px;">
          <div class="card" style="padding:24px;text-align:center;">
            <div style="font-size:36px;margin-bottom:8px;">🏭</div>
            <strong style="color:var(--color-white);font-size:14px;">Производство в Пушкино</strong>
          </div>
          <div class="card" style="padding:24px;text-align:center;">
            <div style="font-size:36px;margin-bottom:8px;">🏆</div>
            <strong style="color:var(--color-white);font-size:14px;">ISO + HACCP</strong>
          </div>
          <div class="card" style="padding:24px;text-align:center;">
            <div style="font-size:36px;margin-bottom:8px;">🥫</div>
            <strong style="color:var(--color-white);font-size:14px;">Банки, ПЭТ, стекло</strong>
          </div>
          <div class="card" style="padding:24px;text-align:center;">
            <div style="font-size:36px;margin-bottom:8px;">🚚</div>
            <strong style="color:var(--color-white);font-size:14px;">Доставка по России</strong>
          </div>
        </div>
      </div>
    </div>
  </section>

  <section class="section section--alt" aria-labelledby="mission-title">
    <div class="container">
      <header class="section-header center">
        <h2 class="section-title" id="mission-title">Наши преимущества</h2>
        <p class="section-lead">Почему более 100 брендов доверяют производство напитков компании МС-Трейд.</p>
      </header>
      <div class="features-list">
        {features_html([
            ('🔬','Сертификаты ISO и HACCP','Наше производство соответствует международным стандартам пищевой безопасности. Контроль качества на каждом этапе.'),
            ('🧪','Собственная лаборатория','Разрабатываем рецептуры с нуля, проводим лабораторный анализ готовой продукции.'),
            ('📈','Любые объёмы','Работаем с минимальными партиями для стартапов и крупнотоннажным производством для ретейлеров.'),
            ('⚡','Быстрый запуск','От заявки до выпуска первой партии — в среднем 1 месяц при наличии рецептуры.'),
            ('🚚','Логистика по России','ЖД-вагоны, автотранспорт, контейнеры — доставим до вашего склада или РЦ сети.'),
            ('🤝','Полный цикл','Рецептура, упаковка, регистрация бренда, производство, доставка — всё в одном месте.'),
        ])}
      </div>
    </div>
  </section>

  <section class="section" aria-labelledby="services-title">
    <div class="container">
      <header class="section-header">
        <h2 class="section-title" id="services-title">Наши услуги</h2>
        <p class="section-lead">Полный комплекс услуг по производству напитков под вашим брендом.</p>
      </header>
      <nav class="links-hub" aria-label="Услуги компании">
        {links_hub([
            ('🏭','Контрактный розлив','https://www.ms-bottrade.ru/uslugi/kontraktnyj-rozliv/'),
            ('🧪','Разработка рецептуры','https://www.ms-bottrade.ru/uslugi/razrabotka-receptury/'),
            ('🥫','Розлив в банки','https://www.ms-bottrade.ru/uslugi/rozliv-v-banki/'),
            ('🧴','Розлив в ПЭТ','https://www.ms-bottrade.ru/uslugi/rozliv-v-pet/'),
            ('🍶','Розлив в стекло','https://www.ms-bottrade.ru/uslugi/rozliv-v-steklo/'),
            ('™️','Регистрация бренда','https://www.ms-bottrade.ru/uslugi/registraciya-brenda/'),
            ('📦','Сырьё и комплектующие','https://www.ms-bottrade.ru/uslugi/syre-i-komplektuyushchie/'),
        ])}
      </nav>
    </div>
  </section>

  <section class="section section--alt" aria-labelledby="contacts-block-title">
    <div class="container">
      <header class="section-header center">
        <h2 class="section-title" id="contacts-block-title">Реквизиты и контакты</h2>
      </header>
      <div class="cards-grid cards-grid--2">
        <div class="card">
          <div class="card__icon" aria-hidden="true">📍</div>
          <h3 class="card__title">Адрес производства</h3>
          <p class="card__text">Московская область, г. Пушкино,<br>1-ый Некрасовский проезд, д.6</p>
        </div>
        <div class="card">
          <div class="card__icon" aria-hidden="true">📞</div>
          <h3 class="card__title">Контакты</h3>
          <p class="card__text">
            Телефон: <a href="tel:+79361417778" style="color:var(--color-accent)">+7 936 141 77 78</a><br>
            Email: <a href="mailto:info@ms-tradecompany.ru" style="color:var(--color-accent)">info@ms-tradecompany.ru</a>
          </p>
        </div>
        <div class="card">
          <div class="card__icon" aria-hidden="true">🕐</div>
          <h3 class="card__title">Режим работы</h3>
          <p class="card__text">Пн–Пт: 9:00–18:00<br>Сб–Вс: выходной</p>
        </div>
        <div class="card">
          <div class="card__icon" aria-hidden="true">🏆</div>
          <h3 class="card__title">Сертификаты</h3>
          <p class="card__text">ISO — международный стандарт менеджмента качества<br>HACCP — анализ рисков и критические контрольные точки</p>
        </div>
      </div>
    </div>
  </section>""",
    cta_title='Обсудить сотрудничество с МС-Трейд',
    cta_text='Оставьте заявку — расскажем подробнее о наших возможностях и ответим на все вопросы.',
    cta_btn='Обсудить сотрудничество',
)

# ══════════════════════════════════════════════
# ПРОИЗВОДСТВО (хаб)
# ══════════════════════════════════════════════
page(
    filename='proizvodstvo.html',
    title='Производство напитков — оборудование и контроль качества — МС-Трейд',
    desc='Современное производство безалкогольных напитков в Пушкино, МО. Автоматизированные линии розлива. Сертификаты ISO, HACCP. Контроль качества на каждом этапе.',
    canonical='https://www.ms-bottrade.ru/proizvodstvo/',
    og_image='https://www.ms-bottrade.ru/wp-content/uploads/og-production.jpg',
    active_section='production',
    breadcrumb_items=[
        ('Главная','https://www.ms-bottrade.ru/'),
        ('Производство','https://www.ms-bottrade.ru/proizvodstvo/'),
    ],
    schema_extra='',
    hero_badge='Производство',
    h1='Производство безалкогольных напитков — <em>современное оборудование</em>',
    hero_desc='Наше производство в Пушкино (МО) оснащено современным автоматизированным оборудованием для розлива в банки, ПЭТ и стекло. Сертификаты ISO и HACCP.',
    hero_stats=[('ISO','Менеджмент качества'),('HACCP','Пищевая безопасность'),('3 линии','Розлива'),('от 1 мес.','Срок запуска')],
    body_html=f"""
  <section class="section" aria-labelledby="equip-title">
    <div class="container">
      <header class="section-header">
        <h2 class="section-title" id="equip-title">Оборудование для розлива напитков</h2>
        <p class="section-lead">Современные автоматизированные линии обеспечивают высокую точность и стабильность производства.</p>
      </header>
      <div class="cards-grid">
        <div class="card">
          <div class="card__icon" aria-hidden="true">🥫</div>
          <h3 class="card__title">Линия розлива в алюминиевые банки</h3>
          <p class="card__text">Автоматизированная линия розлива в банки 0,20 л, 0,33 л и 0,5 л. Высокоточный розлив, автоматическое укупоривание, нанесение этикетки.</p>
          <a href="https://www.ms-bottrade.ru/proizvodstvo/oborudovanie/" class="card__link">Подробнее об оборудовании</a>
        </div>
        <div class="card">
          <div class="card__icon" aria-hidden="true">🧴</div>
          <h3 class="card__title">Линия розлива в ПЭТ-бутылки</h3>
          <p class="card__text">Производство ПЭТ-бутылок методом выдувного формования и розлив в форматах 0,5 л и 1,2 л. Полностью автоматический процесс.</p>
          <a href="https://www.ms-bottrade.ru/proizvodstvo/oborudovanie/" class="card__link">Подробнее об оборудовании</a>
        </div>
        <div class="card">
          <div class="card__icon" aria-hidden="true">🍶</div>
          <h3 class="card__title">Линия розлива в стекло</h3>
          <p class="card__text">Розлив в стеклянные бутылки 0,33 л и 0,5 л. Холодный и горячий розлив в зависимости от рецептуры. Укупорка кроненпробкой и завинчивающейся крышкой.</p>
          <a href="https://www.ms-bottrade.ru/proizvodstvo/oborudovanie/" class="card__link">Подробнее об оборудовании</a>
        </div>
      </div>
    </div>
  </section>

  <section class="section section--alt" aria-labelledby="quality-title">
    <div class="container">
      <header class="section-header center">
        <h2 class="section-title" id="quality-title">Контроль качества на производстве</h2>
        <p class="section-lead">Многоступенчатая система контроля соответствует требованиям ISO и HACCP.</p>
      </header>
      <div class="features-list">
        {features_html([
            ('📥','Входной контроль сырья','Все ингредиенты и тара проходят входной контроль с проверкой сертификатов и органолептических показателей.'),
            ('⚗️','Лабораторный анализ','Физико-химический анализ каждой партии готового напитка: pH, сахар, кислотность, CO₂.'),
            ('🔬','Микробиологический контроль','Проверка на микробиологические показатели согласно ТР ТС 021/2011 — безопасность гарантирована.'),
            ('📋','Документация партии','Каждая партия сопровождается протоколом испытаний и декларацией соответствия.'),
            ('✅','Выходной контроль','100% визуальный контроль укупорки, наполнения и этикетирования перед упаковкой.'),
            ('🗂️','Архивирование образцов','Хранение образцов каждой партии для возможной экспертизы в течение всего срока годности.'),
        ])}
      </div>
      <div style="text-align:center;margin-top:32px;">
        <a href="https://www.ms-bottrade.ru/proizvodstvo/kontrol-kachestva/" class="btn-primary" style="display:inline-flex;align-items:center;gap:8px;">Подробнее о контроле качества →</a>
      </div>
    </div>
  </section>

  <section class="section" aria-labelledby="logistics-title">
    <div class="container">
      <header class="section-header">
        <h2 class="section-title" id="logistics-title">Логистика и доставка готовой продукции</h2>
        <p class="section-lead">Доставляем по всей России — до вашего склада или РЦ.</p>
      </header>
      <div class="cards-grid cards-grid--2">
        <div class="card">
          <div class="card__icon" aria-hidden="true">🚛</div>
          <h3 class="card__title">Автотранспорт</h3>
          <p class="card__text">Доставка рефрижераторами или бортовыми автомобилями по всей России. Оперативно и надёжно для небольших и средних партий.</p>
        </div>
        <div class="card">
          <div class="card__icon" aria-hidden="true">🚂</div>
          <h3 class="card__title">ЖД-вагоны</h3>
          <p class="card__text">Железнодорожные перевозки для крупных партий. Экономичная доставка в регионы России и страны ЕАЭС.</p>
        </div>
        <div class="card">
          <div class="card__icon" aria-hidden="true">📦</div>
          <h3 class="card__title">Контейнеры</h3>
          <p class="card__text">Мультимодальные контейнерные перевозки — оптимально для экспорта и доставки в отдалённые регионы.</p>
        </div>
        <div class="card">
          <div class="card__icon" aria-hidden="true">🏪</div>
          <h3 class="card__title">Доставка в РЦ</h3>
          <p class="card__text">Прямая доставка на распределительные центры торговых сетей в соответствии с требованиями к поставкам.</p>
        </div>
      </div>
      <div style="text-align:center;margin-top:32px;">
        <a href="https://www.ms-bottrade.ru/proizvodstvo/logistika/" class="btn-primary" style="display:inline-flex;align-items:center;gap:8px;">Подробнее о логистике →</a>
      </div>
    </div>
  </section>

  <section class="section section--alt" aria-labelledby="subpages-title">
    <div class="container">
      <header class="section-header">
        <h2 class="section-title" id="subpages-title">Разделы производства</h2>
      </header>
      <nav class="links-hub" aria-label="Разделы производства">
        {links_hub([
            ('⚙️','Оборудование','https://www.ms-bottrade.ru/proizvodstvo/oborudovanie/'),
            ('🔬','Контроль качества','https://www.ms-bottrade.ru/proizvodstvo/kontrol-kachestva/'),
            ('🚚','Логистика и доставка','https://www.ms-bottrade.ru/proizvodstvo/logistika/'),
        ])}
      </nav>
    </div>
  </section>""",
    cta_title='Запустить производство вашего напитка',
    cta_text='Оставьте заявку — расскажем о производственных возможностях и рассчитаем стоимость.',
    cta_btn='Получить консультацию',
)

# ══════════════════════════════════════════════
# ОБОРУДОВАНИЕ
# ══════════════════════════════════════════════
page(
    filename='oborudovanie.html',
    title='Оборудование для розлива напитков — производство МС-Трейд',
    desc='Современные автоматизированные линии розлива в банки, ПЭТ и стекло. Производство МС-Трейд в Пушкино, МО. Сертификаты ISO и HACCP.',
    canonical='https://www.ms-bottrade.ru/proizvodstvo/oborudovanie/',
    og_image='https://www.ms-bottrade.ru/wp-content/uploads/og-equipment.jpg',
    active_section='production',
    breadcrumb_items=[
        ('Главная','https://www.ms-bottrade.ru/'),
        ('Производство','https://www.ms-bottrade.ru/proizvodstvo/'),
        ('Оборудование','https://www.ms-bottrade.ru/proizvodstvo/oborudovanie/'),
    ],
    schema_extra='',
    hero_badge='Производственные линии',
    h1='Оборудование для розлива напитков <em>МС-Трейд</em>',
    hero_desc='Современные автоматизированные линии розлива в алюминиевые банки, ПЭТ-бутылки и стеклянные бутылки. Высокая производительность и точность.',
    hero_stats=[('3 линии','Розлива'),('ISO','Сертификат'),('HACCP','Безопасность'),('Автомат','Управление')],
    body_html=f"""
  <section class="section" aria-labelledby="lines-title">
    <div class="container">
      <header class="section-header">
        <h2 class="section-title" id="lines-title">Производственные линии</h2>
      </header>
      <div class="cards-grid">
        <div class="card">
          <div class="card__icon" aria-hidden="true">🥫</div>
          <h3 class="card__title">Линия розлива в алюминиевые банки</h3>
          <p class="card__text">Автоматизированная линия с системой точного дозирования. Форматы: 0,20 л, 0,33 л, 0,5 л. Технологии горячего и холодного розлива. Встроенная система контроля заполнения.</p>
        </div>
        <div class="card">
          <div class="card__icon" aria-hidden="true">🧴</div>
          <h3 class="card__title">Линия розлива в ПЭТ</h3>
          <p class="card__text">Производство ПЭТ-бутылок методом выдувного формования из преформ. Форматы: 0,5 л и 1,2 л. Розлив под давлением для газированных напитков и без — для негазированных.</p>
        </div>
        <div class="card">
          <div class="card__icon" aria-hidden="true">🍶</div>
          <h3 class="card__title">Линия розлива в стекло</h3>
          <p class="card__text">Розлив в стеклянные бутылки 0,33 л и 0,5 л. Укупорка кроненпробкой, завинчивающейся крышкой или корковой пробкой. Холодный и пастеризационный розлив.</p>
        </div>
        <div class="card">
          <div class="card__icon" aria-hidden="true">🏷️</div>
          <h3 class="card__title">Этикетировочное оборудование</h3>
          <p class="card__text">Автоматическое нанесение самоклеящихся этикеток и термоусадочных гильз. Совместимо со всеми типами тары. Высокая скорость и точность нанесения.</p>
        </div>
        <div class="card">
          <div class="card__icon" aria-hidden="true">📦</div>
          <h3 class="card__title">Упаковочное оборудование</h3>
          <p class="card__text">Автоматическая упаковка в картонные короба, термоусадочную плёнку и на паллеты. Роботизированная паллетизация для крупных партий.</p>
        </div>
        <div class="card">
          <div class="card__icon" aria-hidden="true">⚗️</div>
          <h3 class="card__title">Лабораторное оборудование</h3>
          <p class="card__text">Оснащённая лаборатория для контроля качества: анализаторы pH, рефрактометры, CO₂-метры, микробиологические боксы.</p>
        </div>
      </div>
    </div>
  </section>

  <section class="section section--alt" aria-labelledby="nav-title">
    <div class="container">
      <header class="section-header">
        <h2 class="section-title" id="nav-title">Другие разделы производства</h2>
      </header>
      <nav class="links-hub" aria-label="Разделы производства">
        {links_hub([
            ('🔬','Контроль качества','https://www.ms-bottrade.ru/proizvodstvo/kontrol-kachestva/'),
            ('🚚','Логистика и доставка','https://www.ms-bottrade.ru/proizvodstvo/logistika/'),
            ('🏭','О производстве','https://www.ms-bottrade.ru/proizvodstvo/'),
            ('🏭','Контрактный розлив','https://www.ms-bottrade.ru/uslugi/kontraktnyj-rozliv/'),
        ])}
      </nav>
    </div>
  </section>""",
    cta_title='Разместить производство на наших линиях',
    cta_text='Оставьте заявку — обсудим объёмы и возможности нашего производства.',
    cta_btn='Обсудить производство',
)

# ══════════════════════════════════════════════
# КОНТРОЛЬ КАЧЕСТВА
# ══════════════════════════════════════════════
page(
    filename='kontrol-kachestva.html',
    title='Контроль качества напитков — ISO и HACCP — МС-Трейд',
    desc='Многоступенчатая система контроля качества по стандартам ISO и HACCP. Входной, процессный и выходной контроль на производстве МС-Трейд.',
    canonical='https://www.ms-bottrade.ru/proizvodstvo/kontrol-kachestva/',
    og_image='https://www.ms-bottrade.ru/wp-content/uploads/og-quality.jpg',
    active_section='production',
    breadcrumb_items=[
        ('Главная','https://www.ms-bottrade.ru/'),
        ('Производство','https://www.ms-bottrade.ru/proizvodstvo/'),
        ('Контроль качества','https://www.ms-bottrade.ru/proizvodstvo/kontrol-kachestva/'),
    ],
    schema_extra='',
    hero_badge='ISO + HACCP',
    h1='Контроль качества на производстве <em>МС-Трейд</em>',
    hero_desc='Многоступенчатая система контроля качества от входного контроля сырья до выходного контроля готовой продукции. Соответствие ISO и HACCP.',
    hero_stats=[('ISO','Сертификат'),('HACCP','Безопасность'),('100%','Выходной контроль'),('Каждая партия','Документирование')],
    body_html=f"""
  <section class="section" aria-labelledby="stages-title">
    <div class="container">
      <header class="section-header">
        <h2 class="section-title" id="stages-title">Этапы контроля качества</h2>
      </header>
      <div class="features-list">
        {features_html([
            ('📥','Входной контроль сырья','Каждая партия ингредиентов, тары и упаковочных материалов проверяется по документам (сертификаты, декларации) и органолептическим показателям.'),
            ('⚗️','Контроль производственного процесса','Постоянный мониторинг критических контрольных точек (ККТ) по HACCP: температура, давление, время, дозировка.'),
            ('🔬','Лабораторный анализ','Физико-химический анализ каждой партии: pH, массовая доля сухих веществ (Brix), кислотность, CO₂ в газированных напитках.'),
            ('🦠','Микробиологический контроль','Проверка на КМАФАнМ, БГКП, дрожжи и плесени согласно ТР ТС 021/2011 — полная безопасность продукта.'),
            ('👁️','Визуальный контроль','100% осмотр каждой единицы продукции: герметичность укупорки, правильность этикетирования, внешний вид.'),
            ('📋','Оформление документов','Каждая партия сопровождается протоколом испытаний. По запросу — сертификат качества для торговых партнёров.'),
        ])}
      </div>
    </div>
  </section>

  <section class="section section--alt" aria-labelledby="nav-title">
    <div class="container">
      <header class="section-header">
        <h2 class="section-title" id="nav-title">Другие разделы производства</h2>
      </header>
      <nav class="links-hub" aria-label="Разделы производства">
        {links_hub([
            ('⚙️','Оборудование','https://www.ms-bottrade.ru/proizvodstvo/oborudovanie/'),
            ('🚚','Логистика и доставка','https://www.ms-bottrade.ru/proizvodstvo/logistika/'),
            ('🏭','О производстве','https://www.ms-bottrade.ru/proizvodstvo/'),
        ])}
      </nav>
    </div>
  </section>""",
    cta_title='Производство с гарантией качества',
    cta_text='Доверьте производство напитков МС-Трейд — гарантируем соответствие стандартам ISO и HACCP.',
    cta_btn='Обсудить производство',
)

# ══════════════════════════════════════════════
# ЛОГИСТИКА
# ══════════════════════════════════════════════
page(
    filename='logistika.html',
    title='Логистика и доставка напитков по России — МС-Трейд',
    desc='Доставка готовой продукции ЖД-вагонами, автотранспортом и контейнерами по всей России. Доставка до РЦ торговых сетей. МС-Трейд.',
    canonical='https://www.ms-bottrade.ru/proizvodstvo/logistika/',
    og_image='https://www.ms-bottrade.ru/wp-content/uploads/og-logistics.jpg',
    active_section='production',
    breadcrumb_items=[
        ('Главная','https://www.ms-bottrade.ru/'),
        ('Производство','https://www.ms-bottrade.ru/proizvodstvo/'),
        ('Логистика','https://www.ms-bottrade.ru/proizvodstvo/logistika/'),
    ],
    schema_extra='',
    hero_badge='Доставка по России',
    h1='Логистика и доставка готовой продукции <em>по всей России</em>',
    hero_desc='Организуем доставку готовых напитков от нашего производства до вашего склада или РЦ. ЖД, авто, контейнеры — выберем оптимальный вариант.',
    hero_stats=[('ЖД','Вагоны'),('Авто','Транспорт'),('Контейнеры','Мультимодаль'),('вся Россия','География')],
    body_html=f"""
  <section class="section" aria-labelledby="modes-title">
    <div class="container">
      <header class="section-header">
        <h2 class="section-title" id="modes-title">Способы доставки</h2>
      </header>
      <div class="cards-grid">
        <div class="card">
          <div class="card__icon" aria-hidden="true">🚛</div>
          <h3 class="card__title">Автотранспорт</h3>
          <p class="card__text">Бортовые автомобили и рефрижераторы для доставки партий от паллеты до полной загрузки. Оперативно для центральной России и крупных городов.</p>
        </div>
        <div class="card">
          <div class="card__icon" aria-hidden="true">🚂</div>
          <h3 class="card__title">ЖД-вагоны</h3>
          <p class="card__text">Железнодорожные перевозки для крупных партий в регионы России. Экономичный вариант для удалённых рынков. Организуем погрузку и оформление документов.</p>
        </div>
        <div class="card">
          <div class="card__icon" aria-hidden="true">📦</div>
          <h3 class="card__title">Контейнерные перевозки</h3>
          <p class="card__text">Мультимодальные перевозки контейнерами — для экспорта и отдалённых регионов. Совмещение ЖД и автодоставки «до двери».</p>
        </div>
        <div class="card">
          <div class="card__icon" aria-hidden="true">🏪</div>
          <h3 class="card__title">Доставка в РЦ сетей</h3>
          <p class="card__text">Прямая доставка на распределительные центры федеральных и региональных торговых сетей с соблюдением всех требований к поставкам.</p>
        </div>
      </div>
    </div>
  </section>

  <section class="section section--alt" aria-labelledby="nav-title">
    <div class="container">
      <header class="section-header">
        <h2 class="section-title" id="nav-title">Другие разделы производства</h2>
      </header>
      <nav class="links-hub" aria-label="Разделы производства">
        {links_hub([
            ('⚙️','Оборудование','https://www.ms-bottrade.ru/proizvodstvo/oborudovanie/'),
            ('🔬','Контроль качества','https://www.ms-bottrade.ru/proizvodstvo/kontrol-kachestva/'),
            ('🏭','О производстве','https://www.ms-bottrade.ru/proizvodstvo/'),
            ('🏭','Контрактный розлив','https://www.ms-bottrade.ru/uslugi/kontraktnyj-rozliv/'),
        ])}
      </nav>
    </div>
  </section>""",
    cta_title='Обсудить доставку вашей продукции',
    cta_text='Оставьте заявку — рассчитаем стоимость доставки в ваш регион.',
    cta_btn='Получить расчёт',
)

# ══════════════════════════════════════════════
# БЛОГ
# ══════════════════════════════════════════════
NAV_blog = NAV.replace('{active_company}','').replace('{active_uslugi}','').replace('{active_napitki}','').replace('{active_production}','').replace('{active_blog}','class="active"')

blog_html = f"""<!DOCTYPE html>
<html lang="ru" prefix="og: https://ogp.me/ns#">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Блог о производстве напитков — МС-Трейд</title>
  <meta name="description" content="Блог МС-Трейд: статьи о контрактном розливе, разработке рецептур, трендах рынка напитков и запуске собственного бренда.">
  <link rel="canonical" href="https://www.ms-bottrade.ru/blog/">
  <meta property="og:title" content="Блог о производстве напитков — МС-Трейд">
  <meta property="og:description" content="Статьи о контрактном розливе, разработке рецептур, трендах рынка напитков и запуске бренда.">
  <meta property="og:type" content="website">
  <meta property="og:url" content="https://www.ms-bottrade.ru/blog/">
  <meta property="og:image" content="https://www.ms-bottrade.ru/wp-content/uploads/og-blog.jpg">
  <meta property="og:locale" content="ru_RU">
  <meta property="og:site_name" content="МС-Трейд">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="Блог МС-Трейд — о производстве напитков">
  <meta name="twitter:description" content="Статьи о контрактном розливе, трендах рынка и запуске собственного бренда напитков.">
  <link rel="stylesheet" href="styles.css">
  <script type="application/ld+json">
  {{"@context":"https://schema.org","@graph":[
    {ORG_SCHEMA},
    {{"@type":"WebPage","url":"https://www.ms-bottrade.ru/blog/","name":"Блог МС-Трейд — производство напитков","breadcrumb":{{"@type":"BreadcrumbList","itemListElement":[{{"@type":"ListItem","position":1,"name":"Главная","item":"https://www.ms-bottrade.ru/"}},{{"@type":"ListItem","position":2,"name":"Блог","item":"https://www.ms-bottrade.ru/blog/"}}]}}}}
  ]}}
  </script>
</head>
<body>
{NAV_blog}
<div class="breadcrumbs-wrap">
  <nav aria-label="Хлебные крошки">
    <ol class="breadcrumbs__list" itemscope itemtype="https://schema.org/BreadcrumbList">
      <li class="breadcrumbs__item" itemprop="itemListElement" itemscope itemtype="https://schema.org/ListItem">
        <a href="https://www.ms-bottrade.ru/" itemprop="item"><span itemprop="name">Главная</span></a>
        <meta itemprop="position" content="1">
      </li>
      <li class="breadcrumbs__sep" aria-hidden="true">›</li>
      <li class="breadcrumbs__item breadcrumbs__item--current" itemprop="itemListElement" itemscope itemtype="https://schema.org/ListItem">
        <span itemprop="name">Блог</span>
        <meta itemprop="position" content="2">
      </li>
    </ol>
  </nav>
</div>
<main id="main-content">
  <section class="page-hero" aria-labelledby="page-title">
    <div class="badge">Экспертный контент</div>
    <h1 id="page-title">Блог о производстве <em>безалкогольных напитков</em></h1>
    <p>Статьи экспертов МС-Трейд о контрактном розливе, разработке рецептур, трендах рынка и запуске собственного бренда напитков.</p>
  </section>

  <section class="section" aria-labelledby="articles-title">
    <div class="container">
      <header class="section-header">
        <h2 class="section-title" id="articles-title">Популярные статьи</h2>
        <p class="section-lead">Скоро здесь появятся подробные материалы от наших технологов и маркетологов.</p>
      </header>
      <div class="cards-grid">
        <article class="card">
          <div class="card__icon" aria-hidden="true">🚀</div>
          <h3 class="card__title">Как создать свой бренд напитков в 2025 году</h3>
          <p class="card__text">Пошаговое руководство: от идеи до первой партии на полке магазина. Рецептура, упаковка, регистрация, производство.</p>
          <span class="card__link" style="cursor:default;opacity:0.5;">Скоро</span>
        </article>
        <article class="card">
          <div class="card__icon" aria-hidden="true">💰</div>
          <h3 class="card__title">Сколько стоит контрактный розлив напитков</h3>
          <p class="card__text">Разбираем из чего складывается стоимость контрактного производства: рецептура, сырьё, тара, этикетка, логистика.</p>
          <span class="card__link" style="cursor:default;opacity:0.5;">Скоро</span>
        </article>
        <article class="card">
          <div class="card__icon" aria-hidden="true">⚡</div>
          <h3 class="card__title">Тренды рынка напитков 2025</h3>
          <p class="card__text">Функциональные напитки, безалкогольный алкоголь, ноотропы, адаптогены — что будет востребовано в ближайшие годы.</p>
          <span class="card__link" style="cursor:default;opacity:0.5;">Скоро</span>
        </article>
        <article class="card">
          <div class="card__icon" aria-hidden="true">🥫</div>
          <h3 class="card__title">ПЭТ vs банка vs стекло — какую тару выбрать</h3>
          <p class="card__text">Сравниваем три формата упаковки по стоимости, воспринимаемой ценности, логистике и целевой аудитории.</p>
          <span class="card__link" style="cursor:default;opacity:0.5;">Скоро</span>
        </article>
        <article class="card">
          <div class="card__icon" aria-hidden="true">📋</div>
          <h3 class="card__title">ISO и HACCP: зачем это важно при выборе производителя</h3>
          <p class="card__text">Объясняем, что означают эти сертификаты и как они защищают ваш бренд от репутационных рисков.</p>
          <span class="card__link" style="cursor:default;opacity:0.5;">Скоро</span>
        </article>
        <article class="card">
          <div class="card__icon" aria-hidden="true">📦</div>
          <h3 class="card__title">Минимальный тираж розлива напитков</h3>
          <p class="card__text">Как тестировать рынок с минимальными рисками? Разбираем оптимальные объёмы для стартапов и устоявшихся брендов.</p>
          <span class="card__link" style="cursor:default;opacity:0.5;">Скоро</span>
        </article>
      </div>
    </div>
  </section>

  <section class="section section--alt" aria-labelledby="cta-title">
    <div class="container">
      <div class="cta-block">
        <h2 id="cta-title">Есть вопросы о производстве напитков?</h2>
        <p>Оставьте заявку — эксперты МС-Трейд проконсультируют и ответят на все вопросы.</p>
        <form class="cta-form" action="https://www.ms-bottrade.ru/send/" method="POST" novalidate>
          <input type="text" name="name" placeholder="Ваше имя" autocomplete="name" required aria-label="Ваше имя">
          <input type="tel" name="phone" placeholder="+7 (___) ___-__-__" autocomplete="tel" required aria-label="Телефон">
          <button type="submit" class="btn-primary">Получить консультацию</button>
        </form>
        <p class="cta-note">Нажимая кнопку, вы соглашаетесь с <a href="https://www.ms-bottrade.ru/politika-konfidencialnosti/">политикой конфиденциальности</a>.</p>
      </div>
    </div>
  </section>
</main>
{FOOTER}
</body>
</html>"""
write_file('blog.html', blog_html)

# ══════════════════════════════════════════════
# КОНТАКТЫ
# ══════════════════════════════════════════════
NAV_contacts = NAV.replace('{active_company}','').replace('{active_uslugi}','').replace('{active_napitki}','').replace('{active_production}','').replace('{active_blog}','')

contacts_html = f"""<!DOCTYPE html>
<html lang="ru" prefix="og: https://ogp.me/ns#">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Контакты МС-Трейд — контрактный розлив напитков в Пушкино</title>
  <meta name="description" content="Контакты МС-Трейд: +7 936 141 77 78, info@ms-tradecompany.ru. Адрес: Пушкино, 1-ый Некрасовский проезд д.6. Оставьте заявку на контрактный розлив напитков.">
  <link rel="canonical" href="https://www.ms-bottrade.ru/kontakty/">
  <meta property="og:title" content="Контакты МС-Трейд — контрактный розлив напитков">
  <meta property="og:description" content="+7 936 141 77 78 | info@ms-tradecompany.ru | Пушкино, МО">
  <meta property="og:type" content="website">
  <meta property="og:url" content="https://www.ms-bottrade.ru/kontakty/">
  <meta property="og:image" content="https://www.ms-bottrade.ru/wp-content/uploads/og-contacts.jpg">
  <meta property="og:locale" content="ru_RU">
  <meta property="og:site_name" content="МС-Трейд">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="Контакты МС-Трейд">
  <meta name="twitter:description" content="+7 936 141 77 78 | Пушкино, 1-ый Некрасовский проезд д.6">
  <link rel="stylesheet" href="styles.css">
  <script type="application/ld+json">
  {{"@context":"https://schema.org","@graph":[
    {ORG_SCHEMA},
    {{"@type":"WebPage","url":"https://www.ms-bottrade.ru/kontakty/","name":"Контакты МС-Трейд","breadcrumb":{{"@type":"BreadcrumbList","itemListElement":[{{"@type":"ListItem","position":1,"name":"Главная","item":"https://www.ms-bottrade.ru/"}},{{"@type":"ListItem","position":2,"name":"Контакты","item":"https://www.ms-bottrade.ru/kontakty/"}}]}}}}
  ]}}
  </script>
</head>
<body>
{NAV_contacts}
<div class="breadcrumbs-wrap">
  <nav aria-label="Хлебные крошки">
    <ol class="breadcrumbs__list" itemscope itemtype="https://schema.org/BreadcrumbList">
      <li class="breadcrumbs__item" itemprop="itemListElement" itemscope itemtype="https://schema.org/ListItem">
        <a href="https://www.ms-bottrade.ru/" itemprop="item"><span itemprop="name">Главная</span></a>
        <meta itemprop="position" content="1">
      </li>
      <li class="breadcrumbs__sep" aria-hidden="true">›</li>
      <li class="breadcrumbs__item breadcrumbs__item--current" itemprop="itemListElement" itemscope itemtype="https://schema.org/ListItem">
        <span itemprop="name">Контакты</span>
        <meta itemprop="position" content="2">
      </li>
    </ol>
  </nav>
</div>
<main id="main-content">
  <section class="page-hero" aria-labelledby="page-title">
    <div class="badge">Свяжитесь с нами</div>
    <h1 id="page-title">Контакты <em>МС-Трейд</em></h1>
    <p>Оставьте заявку или позвоните нам — ответим в течение 1 рабочего дня и обсудим ваш проект.</p>
  </section>

  <section class="section" aria-labelledby="contacts-title">
    <div class="container">
      <header class="section-header center">
        <h2 class="section-title" id="contacts-title">Как с нами связаться</h2>
      </header>
      <div class="cards-grid cards-grid--2" style="max-width:800px;margin:0 auto;">
        <div class="card" style="text-align:center;">
          <div class="card__icon" style="margin:0 auto 16px;" aria-hidden="true">📞</div>
          <h3 class="card__title">Телефон</h3>
          <p class="card__text"><a href="tel:+79361417778" style="font-size:20px;font-weight:700;color:var(--color-accent);">+7 936 141 77 78</a><br><span style="font-size:13px;color:var(--color-text-muted);">Пн–Пт: 9:00–18:00</span></p>
        </div>
        <div class="card" style="text-align:center;">
          <div class="card__icon" style="margin:0 auto 16px;" aria-hidden="true">✉️</div>
          <h3 class="card__title">Email</h3>
          <p class="card__text"><a href="mailto:info@ms-tradecompany.ru" style="font-size:18px;font-weight:700;color:var(--color-accent);">info@ms-tradecompany.ru</a><br><span style="font-size:13px;color:var(--color-text-muted);">Ответим в течение 1 рабочего дня</span></p>
        </div>
        <div class="card" style="text-align:center;">
          <div class="card__icon" style="margin:0 auto 16px;" aria-hidden="true">📍</div>
          <h3 class="card__title">Адрес</h3>
          <p class="card__text" style="color:var(--color-text-muted);">Московская область,<br>г. Пушкино,<br>1-ый Некрасовский проезд, д.6</p>
        </div>
        <div class="card" style="text-align:center;">
          <div class="card__icon" style="margin:0 auto 16px;" aria-hidden="true">🕐</div>
          <h3 class="card__title">Режим работы</h3>
          <p class="card__text" style="color:var(--color-text-muted);">Понедельник–Пятница:<br>9:00–18:00<br>Суббота–Воскресенье: выходной</p>
        </div>
      </div>
    </div>
  </section>

  <section class="section section--alt" aria-labelledby="form-title">
    <div class="container">
      <div class="cta-block" style="max-width:700px;">
        <h2 id="form-title">Оставить заявку на контрактный розлив</h2>
        <p>Расскажите о вашем проекте — рассчитаем стоимость и сроки, ответим на все вопросы.</p>
        <form action="https://www.ms-bottrade.ru/send/" method="POST" novalidate>
          <div style="display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-bottom:12px;">
            <input type="text" name="name" placeholder="Ваше имя" autocomplete="name" required aria-label="Имя"
              style="background:rgba(255,255,255,0.05);border:1px solid rgba(255,255,255,0.15);border-radius:8px;padding:13px 18px;color:#fff;font-size:15px;outline:none;width:100%;">
            <input type="tel" name="phone" placeholder="+7 (___) ___-__-__" autocomplete="tel" required aria-label="Телефон"
              style="background:rgba(255,255,255,0.05);border:1px solid rgba(255,255,255,0.15);border-radius:8px;padding:13px 18px;color:#fff;font-size:15px;outline:none;width:100%;">
          </div>
          <input type="email" name="email" placeholder="Email" autocomplete="email" aria-label="Email"
            style="background:rgba(255,255,255,0.05);border:1px solid rgba(255,255,255,0.15);border-radius:8px;padding:13px 18px;color:#fff;font-size:15px;outline:none;width:100%;margin-bottom:12px;display:block;">
          <textarea name="message" placeholder="Расскажите о вашем проекте: тип напитка, объём, тара, сроки..." rows="4"
            style="background:rgba(255,255,255,0.05);border:1px solid rgba(255,255,255,0.15);border-radius:8px;padding:13px 18px;color:#fff;font-size:15px;outline:none;width:100%;margin-bottom:16px;display:block;resize:vertical;font-family:inherit;"></textarea>
          <button type="submit" class="btn-primary" style="width:100%;justify-content:center;">Отправить заявку</button>
        </form>
        <p style="font-size:12px;color:var(--color-text-muted);margin-top:14px;text-align:center;">
          Нажимая «Отправить заявку», вы соглашаетесь с <a href="https://www.ms-bottrade.ru/politika-konfidencialnosti/" style="color:var(--color-text-muted);text-decoration:underline;">политикой конфиденциальности</a>.
        </p>
      </div>
    </div>
  </section>
</main>
{FOOTER}
</body>
</html>"""
write_file('kontakty.html', contacts_html)

# ══════════════════════════════════════════════
# ПОЛИТИКА КОНФИДЕНЦИАЛЬНОСТИ
# ══════════════════════════════════════════════
politika_html = f"""<!DOCTYPE html>
<html lang="ru">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Политика конфиденциальности — МС-Трейд</title>
  <meta name="description" content="Политика конфиденциальности сайта ms-bottrade.ru. Порядок сбора, хранения и обработки персональных данных пользователей.">
  <link rel="canonical" href="https://www.ms-bottrade.ru/politika-konfidencialnosti/">
  <meta name="robots" content="noindex, follow">
  <link rel="stylesheet" href="styles.css">
</head>
<body>
{NAV_contacts}
<div class="breadcrumbs-wrap">
  <nav aria-label="Хлебные крошки">
    <ol class="breadcrumbs__list" itemscope itemtype="https://schema.org/BreadcrumbList">
      <li class="breadcrumbs__item" itemprop="itemListElement" itemscope itemtype="https://schema.org/ListItem">
        <a href="https://www.ms-bottrade.ru/" itemprop="item"><span itemprop="name">Главная</span></a>
        <meta itemprop="position" content="1">
      </li>
      <li class="breadcrumbs__sep">›</li>
      <li class="breadcrumbs__item breadcrumbs__item--current" itemprop="itemListElement" itemscope itemtype="https://schema.org/ListItem">
        <span itemprop="name">Политика конфиденциальности</span>
        <meta itemprop="position" content="2">
      </li>
    </ol>
  </nav>
</div>
<main id="main-content">
  <section class="section" style="padding-top:48px;">
    <div class="container">
      <div style="max-width:820px;">
        <h1 style="font-size:clamp(24px,3vw,38px);font-weight:800;color:var(--color-white);margin-bottom:32px;">Политика конфиденциальности</h1>

        <div style="color:var(--color-text-muted);font-size:15px;line-height:1.75;">

          <h2 style="color:var(--color-white);font-size:20px;font-weight:700;margin:28px 0 12px;">1. Общие положения</h2>
          <p style="margin-bottom:12px;">Настоящая Политика конфиденциальности (далее — Политика) описывает порядок сбора, использования, хранения и защиты персональных данных пользователей сайта <strong style="color:var(--color-text);">ms-bottrade.ru</strong>, принадлежащего компании МС-Трейд (MS-Bottrade).</p>
          <p style="margin-bottom:12px;">Использование сайта означает безоговорочное согласие пользователя с настоящей Политикой и условиями обработки его персональной информации. В случае несогласия с этими условиями пользователь должен воздержаться от использования сайта.</p>

          <h2 style="color:var(--color-white);font-size:20px;font-weight:700;margin:28px 0 12px;">2. Какие данные мы собираем</h2>
          <p style="margin-bottom:8px;">При использовании сайта и заполнении форм обратной связи мы можем собирать следующие данные:</p>
          <ul style="list-style:disc;padding-left:24px;margin-bottom:12px;">
            <li>Имя и фамилия</li>
            <li>Адрес электронной почты</li>
            <li>Номер телефона</li>
            <li>Наименование компании</li>
            <li>Текст сообщения / запроса</li>
            <li>Технические данные браузера и IP-адрес (автоматически через Яндекс.Метрику)</li>
          </ul>

          <h2 style="color:var(--color-white);font-size:20px;font-weight:700;margin:28px 0 12px;">3. Цели использования данных</h2>
          <p style="margin-bottom:8px;">Собранные данные используются исключительно для:</p>
          <ul style="list-style:disc;padding-left:24px;margin-bottom:12px;">
            <li>Обработки и ответа на заявки и запросы пользователей</li>
            <li>Связи с потенциальными клиентами по вопросам производства напитков</li>
            <li>Улучшения работы сайта на основе аналитики</li>
            <li>Рассылки коммерческих предложений (только с согласия пользователя)</li>
          </ul>

          <h2 style="color:var(--color-white);font-size:20px;font-weight:700;margin:28px 0 12px;">4. Передача данных третьим лицам</h2>
          <p style="margin-bottom:12px;">Мы не продаём и не передаём персональные данные пользователей третьим лицам без их согласия, за исключением случаев, предусмотренных действующим законодательством Российской Федерации.</p>
          <p style="margin-bottom:12px;">На сайте используется сервис аналитики Яндекс.Метрика. Яндекс обрабатывает данные в соответствии со своей политикой конфиденциальности.</p>

          <h2 style="color:var(--color-white);font-size:20px;font-weight:700;margin:28px 0 12px;">5. Cookies</h2>
          <p style="margin-bottom:12px;">Сайт использует cookie-файлы для обеспечения работы аналитических сервисов. Cookie не содержат персональных данных. Вы можете отключить cookie в настройках браузера, однако это может повлиять на работу некоторых функций сайта.</p>

          <h2 style="color:var(--color-white);font-size:20px;font-weight:700;margin:28px 0 12px;">6. Защита данных</h2>
          <p style="margin-bottom:12px;">Мы принимаем технические и организационные меры для защиты персональных данных от несанкционированного доступа, изменения, раскрытия или уничтожения. Передача данных осуществляется по защищённому протоколу HTTPS.</p>

          <h2 style="color:var(--color-white);font-size:20px;font-weight:700;margin:28px 0 12px;">7. Права пользователей</h2>
          <p style="margin-bottom:8px;">В соответствии с Федеральным законом №152-ФЗ «О персональных данных» вы имеете право:</p>
          <ul style="list-style:disc;padding-left:24px;margin-bottom:12px;">
            <li>Получить информацию об обработке ваших персональных данных</li>
            <li>Потребовать исправления или удаления ваших данных</li>
            <li>Отозвать согласие на обработку персональных данных</li>
          </ul>
          <p style="margin-bottom:12px;">Для реализации своих прав направьте запрос на email: <a href="mailto:info@ms-tradecompany.ru" style="color:var(--color-accent);">info@ms-tradecompany.ru</a></p>

          <h2 style="color:var(--color-white);font-size:20px;font-weight:700;margin:28px 0 12px;">8. Контакты</h2>
          <p style="margin-bottom:8px;">По всем вопросам, связанным с обработкой персональных данных, обращайтесь:</p>
          <ul style="list-style:none;margin-bottom:12px;">
            <li>Компания: МС-Трейд (MS-Bottrade)</li>
            <li>Адрес: Московская область, г. Пушкино, 1-ый Некрасовский проезд, д.6</li>
            <li>Email: <a href="mailto:info@ms-tradecompany.ru" style="color:var(--color-accent);">info@ms-tradecompany.ru</a></li>
            <li>Телефон: <a href="tel:+79361417778" style="color:var(--color-accent);">+7 936 141 77 78</a></li>
          </ul>

          <h2 style="color:var(--color-white);font-size:20px;font-weight:700;margin:28px 0 12px;">9. Изменения Политики</h2>
          <p>Мы оставляем за собой право вносить изменения в настоящую Политику. Актуальная версия всегда доступна по адресу <a href="https://www.ms-bottrade.ru/politika-konfidencialnosti/" style="color:var(--color-accent);">ms-bottrade.ru/politika-konfidencialnosti/</a>. Дата последнего обновления: февраль 2026 года.</p>
        </div>
      </div>
    </div>
  </section>
</main>
{FOOTER}
</body>
</html>"""
write_file('politika-konfidencialnosti.html', politika_html)

print('\nВсе страницы компании созданы!')
