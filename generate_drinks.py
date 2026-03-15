#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Генератор страниц напитков ms-bottrade.ru"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from generate import page, faq_html, links_hub, features_html, steps_html, BASE

# ══════════════════════════════════════════════
# ЭНЕРГЕТИЧЕСКИЕ НАПИТКИ
# ══════════════════════════════════════════════
page(
    filename='energeticheskie-napitki.html',
    title='Производство энергетических напитков под СТМ — МС-Трейд',
    desc='Контрактное производство энергетиков под вашим брендом. Розлив в банки 0,20–0,5 л. Разработка рецептуры, сертификация, доставка по России.',
    canonical='https://www.ms-bottrade.ru/napitki/energeticheskie-napitki/',
    og_image='https://www.ms-bottrade.ru/wp-content/uploads/og-energy.jpg',
    active_section='napitki',
    breadcrumb_items=[
        ('Главная','https://www.ms-bottrade.ru/'),
        ('Напитки','https://www.ms-bottrade.ru/napitki/'),
        ('Энергетические напитки','https://www.ms-bottrade.ru/napitki/energeticheskie-napitki/'),
    ],
    schema_extra=''',
      {
        "@type": "Service",
        "name": "Производство энергетических напитков под СТМ",
        "description": "Контрактное производство энергетиков под брендом заказчика. Розлив в алюминиевые банки 0,20–0,5 л.",
        "provider": {"@id": "https://www.ms-bottrade.ru/#organization"},
        "serviceType": "Производство энергетических напитков"
      }''',
    hero_badge='Энергетики под СТМ',
    h1='Производство <em>энергетических напитков</em> под собственным брендом',
    hero_desc='Создадим ваш энергетик с нуля: уникальная рецептура, розлив в банки 0,20–0,5 л, этикетка вашего дизайна. ISO, HACCP.',
    hero_stats=[('0,20–0,5 л','Объём банок'),('ISO','Сертификат'),('HACCP','Безопасность'),('от 1 мес.','Запуск')],
    body_html=f"""
  <section class="section" aria-labelledby="why-title">
    <div class="container">
      <header class="section-header">
        <h2 class="section-title" id="why-title">Создайте свой энергетик под собственным брендом</h2>
        <p class="section-lead">Рынок энергетиков в России растёт на 10–15% ежегодно. Запустите свой продукт без вложений в производство.</p>
      </header>
      <div class="features-list">
        {features_html([
            ('📈','Растущий рынок','Энергетические напитки — один из самых динамично растущих сегментов безалкогольного рынка России.'),
            ('💰','Высокая маржа','Средняя наценка на энергетики в рознице 100–300% — один из самых прибыльных сегментов напитков.'),
            ('🎯','Широкая ЦА','Студенты, офисные работники, спортсмены, геймеры — большая и платёжеспособная аудитория.'),
            ('🏷️','Лояльность к новым брендам','Покупатели охотно пробуют новые энергетики — низкий барьер для входа нового бренда.'),
            ('🥫','Идеальная тара','Алюминиевая банка — стандарт категории, высокая воспринимаемая ценность.'),
            ('🚀','Быстрый старт','От идеи до полки — от 1 месяца при наличии рецептуры.'),
        ])}
      </div>
    </div>
  </section>

  <section class="section section--alt" aria-labelledby="comp-title">
    <div class="container">
      <header class="section-header">
        <h2 class="section-title" id="comp-title">Состав энергетического напитка</h2>
        <p class="section-lead">Разрабатываем рецептуру с нуля или работаем с вашим составом.</p>
      </header>
      <div class="cards-grid">
        <div class="card">
          <div class="card__icon" aria-hidden="true">☕</div>
          <h3 class="card__title">Кофеин</h3>
          <p class="card__text">Основной активный компонент. Регулируемое содержание — от классических 32 мг/100 мл до усиленных формул. Природный или синтетический кофеин.</p>
        </div>
        <div class="card">
          <div class="card__icon" aria-hidden="true">⚗️</div>
          <h3 class="card__title">Таурин и гуарана</h3>
          <p class="card__text">Синергетический эффект с кофеином. Улучшение концентрации, снижение утомляемости. Гуарана — натуральный источник кофеина с пролонгированным действием.</p>
        </div>
        <div class="card">
          <div class="card__icon" aria-hidden="true">💊</div>
          <h3 class="card__title">Витамины группы B</h3>
          <p class="card__text">B3 (ниацин), B5, B6, B12 — поддержка энергетического обмена. Усиливают эффект энергетика и являются функциональным преимуществом для маркировки.</p>
        </div>
        <div class="card">
          <div class="card__icon" aria-hidden="true">🌺</div>
          <h3 class="card__title">Ароматизаторы</h3>
          <p class="card__text">Широкая палитра вкусов: классический, ягодный, тропический, цитрусовый, экзотический. Российская и импортная ароматика высокого качества.</p>
        </div>
      </div>
    </div>
  </section>

  <section class="section" aria-labelledby="faq-title">
    <div class="container">
      <header class="section-header center">
        <h2 class="section-title" id="faq-title">Вопросы и ответы</h2>
      </header>
      <div class="faq">
        {faq_html([
            ('Какой минимальный тираж для производства энергетика?','Уточняйте у менеджера — зависит от объёма банки и рецептуры. Работаем с небольшими стартовыми партиями для тестирования рынка.'),
            ('Нужна ли специальная документация для продажи энергетиков?','Да. Требуется декларация соответствия ТР ТС 021/2011 и 022/2011. Помогаем оформить все необходимые документы.'),
            ('Есть ли ограничения по составу энергетиков в России?','Да. Содержание кофеина регулируется ГОСТ Р 52844. Продажа лицам до 18 лет запрещена. Учитываем все требования при разработке рецептуры.'),
            ('Вы разрабатываете уникальную рецептуру?','Да. Создаём уникальный вкус с нуля или адаптируем вашу рецептуру. Готовим пробные образцы для дегустации.'),
            ('Сколько времени займёт запуск производства энергетика?','При наличии рецептуры — около 1 месяца. С разработкой рецептуры — 1,5–2 месяца.'),
        ])}
      </div>
    </div>
  </section>

  <section class="section section--alt" aria-labelledby="links-title">
    <div class="container">
      <header class="section-header">
        <h2 class="section-title" id="links-title">Связанные страницы</h2>
      </header>
      <nav class="links-hub" aria-label="Связанные страницы">
        {links_hub([
            ('🏭','Контрактный розлив','https://www.ms-bottrade.ru/uslugi/kontraktnyj-rozliv/'),
            ('🥫','Розлив в банки','https://www.ms-bottrade.ru/uslugi/rozliv-v-banki/'),
            ('🧪','Разработка рецептуры','https://www.ms-bottrade.ru/uslugi/razrabotka-receptury/'),
            ('🍋','Лимонады','https://www.ms-bottrade.ru/napitki/limonady/'),
            ('💧','Изотоники','https://www.ms-bottrade.ru/napitki/izotonoki/'),
            ('💊','Функциональные напитки','https://www.ms-bottrade.ru/napitki/funkcionalnye-napitki/'),
        ])}
      </nav>
    </div>
  </section>""",
    cta_title='Запустить свой энергетик под ключ',
    cta_text='Оставьте заявку — обсудим рецептуру, объём и сроки запуска вашего энергетика.',
    cta_btn='Обсудить проект',
)

# ══════════════════════════════════════════════
# ЛИМОНАДЫ
# ══════════════════════════════════════════════
page(
    filename='limonady.html',
    title='Производство лимонада под СТМ — контрактный розлив — МС-Трейд',
    desc='Контрактный розлив лимонадов под вашим брендом. Широкая палитра вкусов, натуральные ингредиенты. Банки, ПЭТ, стекло. Разработка рецептуры. ISO, HACCP.',
    canonical='https://www.ms-bottrade.ru/napitki/limonady/',
    og_image='https://www.ms-bottrade.ru/wp-content/uploads/og-lemonade.jpg',
    active_section='napitki',
    breadcrumb_items=[
        ('Главная','https://www.ms-bottrade.ru/'),
        ('Напитки','https://www.ms-bottrade.ru/napitki/'),
        ('Лимонады','https://www.ms-bottrade.ru/napitki/limonady/'),
    ],
    schema_extra=''',
      {
        "@type": "Service",
        "name": "Производство лимонадов под СТМ",
        "description": "Контрактный розлив лимонадов под брендом заказчика. Широкая палитра вкусов, банки, ПЭТ, стекло.",
        "provider": {"@id": "https://www.ms-bottrade.ru/#organization"},
        "serviceType": "Производство лимонадов"
      }''',
    hero_badge='Лимонады под СТМ',
    h1='Производство <em>лимонадов</em> под собственным брендом',
    hero_desc='Создадим ваш лимонад с уникальным вкусом или разольём по вашей рецептуре. Натуральные ингредиенты, яркий дизайн, любая тара.',
    hero_stats=[('20+','Вкусов'),('3 вида','Тары'),('ISO','Сертификат'),('HACCP','Безопасность')],
    body_html=f"""
  <section class="section" aria-labelledby="flavors-title">
    <div class="container">
      <header class="section-header">
        <h2 class="section-title" id="flavors-title">Рецептуры и вкусы лимонадов</h2>
        <p class="section-lead">Разрабатываем уникальные вкусы или работаем с вашей рецептурой. Все тренды рынка в нашем арсенале.</p>
      </header>
      <div class="cards-grid">
        <div class="card">
          <div class="card__icon" aria-hidden="true">🍋</div>
          <h3 class="card__title">Цитрусовые</h3>
          <p class="card__text">Классика жанра: лимон, лайм, грейпфрут, апельсин, мандарин. Освежающий вкус, высокий спрос в сегменте газированных напитков.</p>
        </div>
        <div class="card">
          <div class="card__icon" aria-hidden="true">🍓</div>
          <h3 class="card__title">Ягодные</h3>
          <p class="card__text">Клубника, малина, черника, вишня, смородина, ежевика. Популярны среди женской аудитории и детей. Яркий цвет — отличная полочная привлекательность.</p>
        </div>
        <div class="card">
          <div class="card__icon" aria-hidden="true">🥭</div>
          <h3 class="card__title">Тропические</h3>
          <p class="card__text">Манго, маракуйя, ананас, личи, гуава, кокос-лайм. Экзотические вкусы привлекают молодёжную аудиторию и premium-сегмент.</p>
        </div>
        <div class="card">
          <div class="card__icon" aria-hidden="true">🌿</div>
          <h3 class="card__title">Крафтовые</h3>
          <p class="card__text">Имбирь+лимон, огурец+мята, базилик+лайм, розмарин+грейпфрут. Тренд на натуральность и необычные сочетания — для премиум и HoReCa.</p>
        </div>
      </div>
    </div>
  </section>

  <section class="section section--alt" aria-labelledby="packaging-title">
    <div class="container">
      <header class="section-header center">
        <h2 class="section-title" id="packaging-title">Тара для лимонадов</h2>
        <p class="section-lead">Выберите формат под свою целевую аудиторию и ценовой сегмент.</p>
      </header>
      <div class="cards-grid">
        <div class="card">
          <div class="card__icon" aria-hidden="true">🥫</div>
          <h3 class="card__title">Алюминиевые банки</h3>
          <p class="card__text">0,33 л и 0,5 л. Для HoReCa, магазинов у дома, маркетплейсов. Яркий дизайн, удобство.</p>
          <a href="https://www.ms-bottrade.ru/uslugi/rozliv-v-banki/" class="card__link">Подробнее</a>
        </div>
        <div class="card">
          <div class="card__icon" aria-hidden="true">🧴</div>
          <h3 class="card__title">ПЭТ-бутылки</h3>
          <p class="card__text">0,5 л и 1,2 л. Экономичный формат для масс-маркета и торговых сетей.</p>
          <a href="https://www.ms-bottrade.ru/uslugi/rozliv-v-pet/" class="card__link">Подробнее</a>
        </div>
        <div class="card">
          <div class="card__icon" aria-hidden="true">🍶</div>
          <h3 class="card__title">Стеклянные бутылки</h3>
          <p class="card__text">0,33 л и 0,5 л. Премиум-сегмент, рестораны, крафтовые бренды.</p>
          <a href="https://www.ms-bottrade.ru/uslugi/rozliv-v-steklo/" class="card__link">Подробнее</a>
        </div>
      </div>
    </div>
  </section>

  <section class="section" aria-labelledby="faq-title">
    <div class="container">
      <header class="section-header center">
        <h2 class="section-title" id="faq-title">Вопросы и ответы</h2>
      </header>
      <div class="faq">
        {faq_html([
            ('Можно ли сделать лимонад без сахара?','Да. Производим лимонады с сахаром, на фруктозе, стевии, сукралозе и других подсластителях — в том числе 0 калорий.'),
            ('Можно ли использовать натуральные ингредиенты?','Да. Работаем с натуральными экстрактами, соками и ароматизаторами идентичными натуральным. Отразим это на этикетке.'),
            ('Сколько вкусов можно запустить сразу?','Нет ограничений по количеству вкусов. Обычно стартапы начинают с 2–3 позиций, масштабируясь по результатам продаж.'),
            ('Какой срок годности у лимонадов?','Зависит от состава и типа тары. В среднем 6–12 месяцев при правильном хранении. Обсуждается при разработке рецептуры.'),
            ('Вы помогаете с дизайном этикетки?','Наши партнёры-дизайнеры создадут дизайн, учитывая требования маркировки по ТР ТС 022/2011.'),
        ])}
      </div>
    </div>
  </section>

  <section class="section section--alt" aria-labelledby="links-title">
    <div class="container">
      <header class="section-header">
        <h2 class="section-title" id="links-title">Связанные страницы</h2>
      </header>
      <nav class="links-hub" aria-label="Связанные страницы">
        {links_hub([
            ('🏭','Контрактный розлив','https://www.ms-bottrade.ru/uslugi/kontraktnyj-rozliv/'),
            ('🧪','Разработка рецептуры','https://www.ms-bottrade.ru/uslugi/razrabotka-receptury/'),
            ('⚡','Энергетические напитки','https://www.ms-bottrade.ru/napitki/energeticheskie-napitki/'),
            ('🍵','Холодные чаи','https://www.ms-bottrade.ru/napitki/holodnye-chai/'),
            ('🌊','Вода','https://www.ms-bottrade.ru/napitki/voda/'),
        ])}
      </nav>
    </div>
  </section>""",
    cta_title='Создать свой лимонад под брендом',
    cta_text='Оставьте заявку — обсудим вкус, тару и объём. Ответим в течение 1 рабочего дня.',
    cta_btn='Обсудить проект',
)

# ══════════════════════════════════════════════
# ХОЛОДНЫЕ ЧАИ
# ══════════════════════════════════════════════
page(
    filename='holodnye-chai.html',
    title='Производство холодного чая под своим брендом — МС-Трейд',
    desc='Контрактный розлив холодного чая под вашим брендом. Чёрный, зелёный, травяной, матча. Стекло, ПЭТ. Разработка рецептуры. ISO, HACCP.',
    canonical='https://www.ms-bottrade.ru/napitki/holodnye-chai/',
    og_image='https://www.ms-bottrade.ru/wp-content/uploads/og-tea.jpg',
    active_section='napitki',
    breadcrumb_items=[
        ('Главная','https://www.ms-bottrade.ru/'),
        ('Напитки','https://www.ms-bottrade.ru/napitki/'),
        ('Холодные чаи','https://www.ms-bottrade.ru/napitki/holodnye-chai/'),
    ],
    schema_extra=''',
      {
        "@type": "Service",
        "name": "Производство холодного чая под СТМ",
        "description": "Контрактный розлив холодного чая под брендом заказчика. Чёрный, зелёный, матча, травяной. Стекло, ПЭТ.",
        "provider": {"@id": "https://www.ms-bottrade.ru/#organization"},
        "serviceType": "Производство холодного чая"
      }''',
    hero_badge='Холодный чай под СТМ',
    h1='Производство <em>холодного чая</em> под собственным брендом',
    hero_desc='Создадим рецептуру холодного чая любого направления. Натуральные чайные экстракты, минимум консервантов, стекло или ПЭТ на выбор.',
    hero_stats=[('6+','Видов чая'),('ISO','Сертификат'),('HACCP','Безопасность'),('от 1 мес.','Запуск')],
    body_html=f"""
  <section class="section" aria-labelledby="types-title">
    <div class="container">
      <header class="section-header">
        <h2 class="section-title" id="types-title">Виды холодного чая для производства</h2>
        <p class="section-lead">Работаем со всеми видами чайной базы и фруктово-ягодными добавками.</p>
      </header>
      <div class="cards-grid">
        <div class="card">
          <div class="card__icon" aria-hidden="true">🍵</div>
          <h3 class="card__title">Чёрный чай</h3>
          <p class="card__text">Классика холодного чая. Насыщенный вкус, узнаваемость. Варианты: с лимоном, персиком, малиной, гибискусом. Высокий спрос в масс-маркете.</p>
        </div>
        <div class="card">
          <div class="card__icon" aria-hidden="true">🌿</div>
          <h3 class="card__title">Зелёный чай</h3>
          <p class="card__text">Лёгкий и освежающий. Популярен у аудитории ЗОЖ. Варианты: классический, с жасмином, с мятой, с имбирём, с лимоном.</p>
        </div>
        <div class="card">
          <div class="card__icon" aria-hidden="true">🍵</div>
          <h3 class="card__title">Матча</h3>
          <p class="card__text">Тренд последних лет. Высокое содержание антиоксидантов, богатый вкус. Популярен в премиум-сегменте и среди молодой аудитории.</p>
        </div>
        <div class="card">
          <div class="card__icon" aria-hidden="true">🌸</div>
          <h3 class="card__title">Травяные чаи</h3>
          <p class="card__text">Ромашка, мята, шиповник, гибискус, мелисса. Натуральный и полезный образ, нет кофеина — подходит для широкой аудитории включая детей.</p>
        </div>
        <div class="card">
          <div class="card__icon" aria-hidden="true">🍑</div>
          <h3 class="card__title">Фруктовый чай</h3>
          <p class="card__text">Чайная основа с добавлением фруктовых или ягодных вкусов. Персик, яблоко, малина, манго — популярные массовые вкусы.</p>
        </div>
        <div class="card">
          <div class="card__icon" aria-hidden="true">🥛</div>
          <h3 class="card__title">Чай с молоком</h3>
          <p class="card__text">Тайский молочный чай, раф-чай, матча-латте в холодном варианте. Растущий тренд, высокая маржинальность.</p>
        </div>
      </div>
    </div>
  </section>

  <section class="section section--alt" aria-labelledby="packaging-title">
    <div class="container">
      <header class="section-header center">
        <h2 class="section-title" id="packaging-title">Тара для холодного чая</h2>
      </header>
      <div class="cards-grid cards-grid--2">
        <div class="card">
          <div class="card__icon" aria-hidden="true">🍶</div>
          <h3 class="card__title">Стекло 0,33 / 0,5 л — Премиум</h3>
          <p class="card__text">Натуральный образ, высокая полочная привлекательность. Идеально для крафтовых брендов, HoReCa, healthy-сегмента и маркетплейсов.</p>
          <a href="https://www.ms-bottrade.ru/uslugi/rozliv-v-steklo/" class="card__link">Подробнее о розливе в стекло</a>
        </div>
        <div class="card">
          <div class="card__icon" aria-hidden="true">🧴</div>
          <h3 class="card__title">ПЭТ 0,5 / 1,2 л — Масс-маркет</h3>
          <p class="card__text">Экономичный формат для торговых сетей и дискаунтеров. Большой объём 1,2 л выгоден для домашнего потребления.</p>
          <a href="https://www.ms-bottrade.ru/uslugi/rozliv-v-pet/" class="card__link">Подробнее о розливе в ПЭТ</a>
        </div>
      </div>
    </div>
  </section>

  <section class="section" aria-labelledby="faq-title">
    <div class="container">
      <header class="section-header center">
        <h2 class="section-title" id="faq-title">Вопросы и ответы</h2>
      </header>
      <div class="faq">
        {faq_html([
            ('Используете ли вы натуральные чайные экстракты?','Да. Работаем с натуральными экстрактами чёрного, зелёного чая, матча и трав. Также доступны ароматизаторы идентичные натуральным.'),
            ('Можно ли сделать чай без сахара и консервантов?','Да. Производим чаи без сахара (на стевии), с минимальным содержанием консервантов или без них — при соответствующей технологии.'),
            ('Какой срок годности у холодного чая?','В стекле и ПЭТ — от 6 до 12 месяцев при надлежащем хранении. Зависит от рецептуры и наличия консервантов.'),
            ('С какого объёма можно начать производство?','Уточняйте у менеджера. Работаем с небольшими стартовыми партиями для тестирования рынка.'),
            ('Вы делаете газированный холодный чай?','Да. Возможен как негазированный, так и слабогазированный или сильногазированный вариант холодного чая.'),
        ])}
      </div>
    </div>
  </section>

  <section class="section section--alt" aria-labelledby="links-title">
    <div class="container">
      <header class="section-header">
        <h2 class="section-title" id="links-title">Связанные страницы</h2>
      </header>
      <nav class="links-hub" aria-label="Связанные страницы">
        {links_hub([
            ('🏭','Контрактный розлив','https://www.ms-bottrade.ru/uslugi/kontraktnyj-rozliv/'),
            ('🧪','Разработка рецептуры','https://www.ms-bottrade.ru/uslugi/razrabotka-receptury/'),
            ('🍶','Розлив в стекло','https://www.ms-bottrade.ru/uslugi/rozliv-v-steklo/'),
            ('🍋','Лимонады','https://www.ms-bottrade.ru/napitki/limonady/'),
            ('💊','Функциональные напитки','https://www.ms-bottrade.ru/napitki/funkcionalnye-napitki/'),
        ])}
      </nav>
    </div>
  </section>""",
    cta_title='Создать холодный чай под своим брендом',
    cta_text='Оставьте заявку — обсудим вкус, рецептуру и тару. Ответим в течение 1 рабочего дня.',
    cta_btn='Обсудить проект',
)

# ══════════════════════════════════════════════
# ИЗОТОНИКИ
# ══════════════════════════════════════════════
page(
    filename='izotonoki.html',
    title='Производство изотоников под СТМ — контрактный розлив — МС-Трейд',
    desc='Контрактное производство изотонических напитков под вашим брендом. Электролиты, витамины. Банки, ПЭТ. Разработка рецептуры. ISO, HACCP.',
    canonical='https://www.ms-bottrade.ru/napitki/izotonoki/',
    og_image='https://www.ms-bottrade.ru/wp-content/uploads/og-isotonic.jpg',
    active_section='napitki',
    breadcrumb_items=[
        ('Главная','https://www.ms-bottrade.ru/'),
        ('Напитки','https://www.ms-bottrade.ru/napitki/'),
        ('Изотоники','https://www.ms-bottrade.ru/napitki/izotonoki/'),
    ],
    schema_extra=''',
      {
        "@type": "Service",
        "name": "Производство изотонических напитков под СТМ",
        "description": "Контрактный розлив изотоников под брендом заказчика. Электролиты, витамины, банки и ПЭТ.",
        "provider": {"@id": "https://www.ms-bottrade.ru/#organization"},
        "serviceType": "Производство изотоников"
      }''',
    hero_badge='Спортивные напитки под СТМ',
    h1='Производство <em>изотонических напитков</em> под собственным брендом',
    hero_desc='Создадим изотоник с оптимальным балансом электролитов и витаминов. Розлив в банки 0,5 л и ПЭТ 0,5/1,2 л. ISO, HACCP.',
    hero_stats=[('Электролиты','Na, K, Mg, Ca'),('ISO','Сертификат'),('HACCP','Безопасность'),('ЗОЖ','Тренд')],
    body_html=f"""
  <section class="section" aria-labelledby="comp-title">
    <div class="container">
      <header class="section-header">
        <h2 class="section-title" id="comp-title">Состав изотонических напитков</h2>
        <p class="section-lead">Разрабатываем сбалансированный состав или работаем с вашей рецептурой.</p>
      </header>
      <div class="features-list">
        {features_html([
            ('🧂','Электролиты','Натрий, калий, магний, кальций — восстановление водно-солевого баланса после физической нагрузки.'),
            ('⚡','Углеводы','Быстрые углеводы для восполнения запасов гликогена. Сахар, глюкоза, фруктоза или их комбинация.'),
            ('💊','Витамины','Витамин C, B6, B12, пантотеновая кислота — поддержка иммунитета и энергетического обмена.'),
            ('🌺','Ароматизаторы','Широкий выбор спортивных вкусов: цитрус, лесные ягоды, тропик, арбуз, гранат. Яркий цвет.'),
            ('💧','Низкая калорийность','Изотоники содержат меньше сахара, чем обычные напитки — актуально для аудитории ЗОЖ.'),
            ('🔬','Осмолярность','Изотоническое решение (280–320 мОсм/кг) оптимально усваивается организмом во время нагрузки.'),
        ])}
      </div>
    </div>
  </section>

  <section class="section section--alt" aria-labelledby="audience-title">
    <div class="container">
      <header class="section-header center">
        <h2 class="section-title" id="audience-title">Для кого производство изотоников</h2>
      </header>
      <div class="cards-grid">
        <div class="card">
          <div class="card__icon" aria-hidden="true">🏋️</div>
          <h3 class="card__title">Фитнес-клубы и спортзалы</h3>
          <p class="card__text">Собственный изотоник под брендом клуба — дополнительная выручка и укрепление бренда.</p>
        </div>
        <div class="card">
          <div class="card__icon" aria-hidden="true">🛍️</div>
          <h3 class="card__title">Спортивные магазины</h3>
          <p class="card__text">СТМ-изотоник рядом с брендовыми продуктами — более высокая маржа при конкурентной цене.</p>
        </div>
        <div class="card">
          <div class="card__icon" aria-hidden="true">📱</div>
          <h3 class="card__title">Маркетплейсы</h3>
          <p class="card__text">Собственный бренд изотоников на Wildberries или Ozon — растущий канал сбыта спортивного питания.</p>
        </div>
        <div class="card">
          <div class="card__icon" aria-hidden="true">🏃</div>
          <h3 class="card__title">Спортивные федерации</h3>
          <p class="card__text">Официальный напиток команды или федерации — статус, узнаваемость и коммерческий потенциал.</p>
        </div>
      </div>
    </div>
  </section>

  <section class="section" aria-labelledby="faq-title">
    <div class="container">
      <header class="section-header center">
        <h2 class="section-title" id="faq-title">Вопросы и ответы</h2>
      </header>
      <div class="faq">
        {faq_html([
            ('Чем изотоник отличается от энергетика?','Изотоник восполняет потери воды и электролитов при физической нагрузке. Энергетик содержит кофеин и стимуляторы. Изотоник мягче и подходит для детей, беременных и спортсменов.'),
            ('Можно ли сделать изотоник без сахара?','Да. Производим изотоники на сахаре, фруктозе, стевии или сукралозе. Возможен вариант с 0 добавленного сахара.'),
            ('Какие документы нужны для продажи изотоников?','Декларация соответствия по ТР ТС 021/2011 и 022/2011. Помогаем получить все необходимые документы.'),
            ('С какого объёма можно начать?','Уточняйте у менеджера — тираж зависит от тары и рецептуры. Стартовые партии для тестирования рынка доступны.'),
            ('Вы разрабатываете рецептуру изотоника?','Да. Разрабатываем рецептуру с нуля или адаптируем вашу. Готовим пробные образцы для утверждения.'),
        ])}
      </div>
    </div>
  </section>

  <section class="section section--alt" aria-labelledby="links-title">
    <div class="container">
      <header class="section-header">
        <h2 class="section-title" id="links-title">Связанные страницы</h2>
      </header>
      <nav class="links-hub" aria-label="Связанные страницы">
        {links_hub([
            ('🏭','Контрактный розлив','https://www.ms-bottrade.ru/uslugi/kontraktnyj-rozliv/'),
            ('🧪','Разработка рецептуры','https://www.ms-bottrade.ru/uslugi/razrabotka-receptury/'),
            ('🥫','Розлив в банки','https://www.ms-bottrade.ru/uslugi/rozliv-v-banki/'),
            ('⚡','Энергетические напитки','https://www.ms-bottrade.ru/napitki/energeticheskie-napitki/'),
            ('💊','Функциональные напитки','https://www.ms-bottrade.ru/napitki/funkcionalnye-napitki/'),
        ])}
      </nav>
    </div>
  </section>""",
    cta_title='Запустить изотоник под своим брендом',
    cta_text='Оставьте заявку — обсудим рецептуру, объём и сроки. Ответим в течение 1 рабочего дня.',
    cta_btn='Обсудить проект',
)

# ══════════════════════════════════════════════
# ФУНКЦИОНАЛЬНЫЕ НАПИТКИ
# ══════════════════════════════════════════════
page(
    filename='funkcionalnye-napitki.html',
    title='Производство функциональных напитков под СТМ — МС-Трейд',
    desc='Контрактное производство функциональных напитков с коллагеном, витаминами, адаптогенами под вашим брендом. Разработка рецептуры. ISO, HACCP.',
    canonical='https://www.ms-bottrade.ru/napitki/funkcionalnye-napitki/',
    og_image='https://www.ms-bottrade.ru/wp-content/uploads/og-functional.jpg',
    active_section='napitki',
    breadcrumb_items=[
        ('Главная','https://www.ms-bottrade.ru/'),
        ('Напитки','https://www.ms-bottrade.ru/napitki/'),
        ('Функциональные напитки','https://www.ms-bottrade.ru/napitki/funkcionalnye-napitki/'),
    ],
    schema_extra=''',
      {
        "@type": "Service",
        "name": "Производство функциональных напитков под СТМ",
        "description": "Контрактный розлив функциональных напитков с активными ингредиентами под брендом заказчика.",
        "provider": {"@id": "https://www.ms-bottrade.ru/#organization"},
        "serviceType": "Производство функциональных напитков"
      }''',
    hero_badge='Функциональные напитки',
    h1='Производство <em>функциональных напитков</em> под собственным брендом',
    hero_desc='Напитки с добавленной пользой — самый быстрорастущий сегмент рынка. Коллаген, витамины, адаптогены, пробиотики — разработаем формулу под ваш бренд.',
    hero_stats=[('Wellness','Главный тренд'),('ISO','Сертификат'),('HACCP','Безопасность'),('Premium','Сегмент')],
    body_html=f"""
  <section class="section" aria-labelledby="types-title">
    <div class="container">
      <header class="section-header">
        <h2 class="section-title" id="types-title">Виды функциональных напитков</h2>
        <p class="section-lead">Разрабатываем формулы для разных потребностей и целевых аудиторий.</p>
      </header>
      <div class="cards-grid">
        <div class="card">
          <div class="card__icon" aria-hidden="true">✨</div>
          <h3 class="card__title">Beauty — красота</h3>
          <p class="card__text">Коллаген, гиалуроновая кислота, биотин, витамин C, цинк. Для поддержки кожи, волос и ногтей. Популярен среди женской аудитории 25–45 лет.</p>
        </div>
        <div class="card">
          <div class="card__icon" aria-hidden="true">⚡</div>
          <h3 class="card__title">Energy — энергия</h3>
          <p class="card__text">Женьшень, гуарана, B12, L-карнитин, коэнзим Q10. Мягкая и устойчивая энергия без резкого подъёма и падения, как у кофеина.</p>
        </div>
        <div class="card">
          <div class="card__icon" aria-hidden="true">😌</div>
          <h3 class="card__title">Relax — расслабление</h3>
          <p class="card__text">Мелатонин, магний, L-теанин, ашваганда, валериана. Для снижения стресса и улучшения качества сна. Растущий тренд антистресс-напитков.</p>
        </div>
        <div class="card">
          <div class="card__icon" aria-hidden="true">💪</div>
          <h3 class="card__title">Sport — спорт</h3>
          <p class="card__text">BCAA, электролиты, глютамин, витамины группы B. Для восстановления после тренировок и поддержки мышц.</p>
        </div>
        <div class="card">
          <div class="card__icon" aria-hidden="true">🛡️</div>
          <h3 class="card__title">Immunity — иммунитет</h3>
          <p class="card__text">Витамины C и D, цинк, пробиотики, эхинацея, бета-глюканы. Особенно актуален в осенне-зимний период.</p>
        </div>
        <div class="card">
          <div class="card__icon" aria-hidden="true">🧠</div>
          <h3 class="card__title">Brain — когнитив</h3>
          <p class="card__text">Ноотропы, омега-3, фосфатидилсерин, L-теанин + кофеин. Для улучшения концентрации, памяти и ясности мышления.</p>
        </div>
      </div>
    </div>
  </section>

  <section class="section section--alt" aria-labelledby="faq-title">
    <div class="container">
      <header class="section-header center">
        <h2 class="section-title" id="faq-title">Вопросы и ответы</h2>
      </header>
      <div class="faq">
        {faq_html([
            ('Регулируются ли функциональные напитки особыми правилами?','Функциональные напитки регулируются ТР ТС 021/2011 (безопасность пищевой продукции) и 022/2011 (маркировка). При использовании некоторых ингредиентов может потребоваться свидетельство о гос. регистрации.'),
            ('Можно ли указать конкретные полезные свойства на этикетке?','Да, при соответствии требованиям ТР ТС 027/2012 о специализированной пищевой продукции. Помогаем разработать корректную маркировку.'),
            ('Вы работаете с сертифицированными ингредиентами?','Да. Все функциональные ингредиенты поставляются с документами качества, сертификатами и декларациями соответствия.'),
            ('Как долго разрабатывается рецептура функционального напитка?','От 3 до 6 недель в зависимости от сложности состава. Нестандартные ингредиенты могут увеличить срок.'),
            ('Какой минимальный тираж?','Уточняйте у менеджера — зависит от состава и тары. Работаем в том числе с небольшими стартовыми объёмами.'),
        ])}
      </div>
    </div>
  </section>

  <section class="section" aria-labelledby="links-title">
    <div class="container">
      <header class="section-header">
        <h2 class="section-title" id="links-title">Связанные страницы</h2>
      </header>
      <nav class="links-hub" aria-label="Связанные страницы">
        {links_hub([
            ('🧪','Разработка рецептуры','https://www.ms-bottrade.ru/uslugi/razrabotka-receptury/'),
            ('🏭','Контрактный розлив','https://www.ms-bottrade.ru/uslugi/kontraktnyj-rozliv/'),
            ('💧','Изотоники','https://www.ms-bottrade.ru/napitki/izotonoki/'),
            ('🍵','Холодные чаи','https://www.ms-bottrade.ru/napitki/holodnye-chai/'),
        ])}
      </nav>
    </div>
  </section>""",
    cta_title='Создать функциональный напиток под брендом',
    cta_text='Оставьте заявку — обсудим состав, рецептуру и тару. Ответим в течение 1 рабочего дня.',
    cta_btn='Обсудить проект',
)

# ══════════════════════════════════════════════
# ВОДА
# ══════════════════════════════════════════════
page(
    filename='voda.html',
    title='Розлив воды под заказ — производство воды под своим брендом — МС-Трейд',
    desc='Контрактный розлив питьевой воды под вашим брендом. Газированная и негазированная. ПЭТ 0,5–1,2 л, стекло 0,33–0,5 л. ISO, HACCP. Доставка по России.',
    canonical='https://www.ms-bottrade.ru/napitki/voda/',
    og_image='https://www.ms-bottrade.ru/wp-content/uploads/og-water.jpg',
    active_section='napitki',
    breadcrumb_items=[
        ('Главная','https://www.ms-bottrade.ru/'),
        ('Напитки','https://www.ms-bottrade.ru/napitki/'),
        ('Вода','https://www.ms-bottrade.ru/napitki/voda/'),
    ],
    schema_extra=''',
      {
        "@type": "Service",
        "name": "Розлив воды под заказ",
        "description": "Контрактный розлив питьевой воды под брендом заказчика. Газированная и негазированная. ПЭТ 0,5/1,2 л, стекло 0,33/0,5 л.",
        "provider": {"@id": "https://www.ms-bottrade.ru/#organization"},
        "serviceType": "Розлив воды под заказ"
      }''',
    hero_badge='Вода под СТМ',
    h1='Производство питьевой воды <em>под собственным брендом</em>',
    hero_desc='Розлив питьевой воды под вашим брендом — газированная и негазированная, ПЭТ и стекло. Базовый и надёжный продукт с высоким спросом.',
    hero_stats=[('ПЭТ 0,5/1,2 л','Форматы'),('Стекло 0,33/0,5 л','Премиум'),('ISO','Сертификат'),('HACCP','Безопасность')],
    body_html=f"""
  <section class="section" aria-labelledby="types-title">
    <div class="container">
      <header class="section-header">
        <h2 class="section-title" id="types-title">Виды воды для контрактного производства</h2>
      </header>
      <div class="cards-grid cards-grid--2">
        <div class="card">
          <div class="card__icon" aria-hidden="true">💧</div>
          <h3 class="card__title">Питьевая негазированная</h3>
          <p class="card__text">Очищенная питьевая вода без газа. Самый популярный формат для всех каналов продаж. ПЭТ 0,5 л и 1,2 л, стекло 0,33 и 0,5 л.</p>
        </div>
        <div class="card">
          <div class="card__icon" aria-hidden="true">🫧</div>
          <h3 class="card__title">Питьевая газированная</h3>
          <p class="card__text">Вода с добавлением CO₂. Популярна в ресторанах и кафе. Стекло — премиум формат для HoReCa. ПЭТ — масс-маркет.</p>
        </div>
        <div class="card">
          <div class="card__icon" aria-hidden="true">⚗️</div>
          <h3 class="card__title">Слабогазированная</h3>
          <p class="card__text">Умеренное содержание газа. Популярна среди тех, кто не любит сильную газацию, но предпочитает лёгкую игристость.</p>
        </div>
        <div class="card">
          <div class="card__icon" aria-hidden="true">🌿</div>
          <h3 class="card__title">Минерализованная</h3>
          <p class="card__text">Вода с добавлением минеральных солей для улучшения вкуса и пользы. Натрий, магний, кальций — в оптимальном балансе.</p>
        </div>
      </div>
    </div>
  </section>

  <section class="section section--alt" aria-labelledby="audience-title">
    <div class="container">
      <header class="section-header center">
        <h2 class="section-title" id="audience-title">Кому подходит вода под СТМ</h2>
      </header>
      <div class="features-list">
        {features_html([
            ('🏢','Корпоративные бренды','Вода с логотипом компании — для офисов, конференций, корпоративных мероприятий. Статусный подарок.'),
            ('🍽️','HoReCa','Рестораны, кафе и отели с собственной маркой воды — повышение ценности бренда заведения.'),
            ('🏋️','Фитнес-клубы','Вода под брендом клуба — дополнительная выручка и продвижение бренда среди членов клуба.'),
            ('🛒','Торговые сети','СТМ-вода в ассортименте ритейлера — более высокая маржа по сравнению с брендовыми марками.'),
            ('📱','Маркетплейсы','Продажа воды на Wildberries и Ozon под своим брендом — растущий канал для СТМ-продуктов.'),
            ('🎁','Промо и сувениры','Именные бутылки для мероприятий, конференций, свадеб и корпоративных подарков.'),
        ])}
      </div>
    </div>
  </section>

  <section class="section" aria-labelledby="faq-title">
    <div class="container">
      <header class="section-header center">
        <h2 class="section-title" id="faq-title">Вопросы и ответы</h2>
      </header>
      <div class="faq">
        {faq_html([
            ('Откуда берётся вода для розлива?','Мы используем очищенную питьевую воду, прошедшую многоступенчатую очистку. Качество воды соответствует ГОСТ Р 52109 и ТР ТС 021/2011.'),
            ('Какой минимальный тираж для розлива воды?','Уточняйте у менеджера — зависит от формата тары. Корпоративные партии и небольшие тиражи доступны.'),
            ('Можно ли сделать именные бутылки для мероприятия?','Да. Изготавливаем именные этикетки с вашим дизайном и логотипом. Обсуждаем тираж и сроки индивидуально.'),
            ('Какие документы предоставляете?','Декларация соответствия ТР ТС 021/2011, протокол испытаний, сертификат качества воды.'),
            ('Вы доставляете по России?','Да. Доставляем автотранспортом, ЖД и контейнерами по всей России.'),
        ])}
      </div>
    </div>
  </section>

  <section class="section section--alt" aria-labelledby="links-title">
    <div class="container">
      <header class="section-header">
        <h2 class="section-title" id="links-title">Связанные страницы</h2>
      </header>
      <nav class="links-hub" aria-label="Связанные страницы">
        {links_hub([
            ('🏭','Контрактный розлив','https://www.ms-bottrade.ru/uslugi/kontraktnyj-rozliv/'),
            ('🧴','Розлив в ПЭТ','https://www.ms-bottrade.ru/uslugi/rozliv-v-pet/'),
            ('🍶','Розлив в стекло','https://www.ms-bottrade.ru/uslugi/rozliv-v-steklo/'),
            ('🍵','Холодные чаи','https://www.ms-bottrade.ru/napitki/holodnye-chai/'),
            ('💧','Изотоники','https://www.ms-bottrade.ru/napitki/izotonoki/'),
        ])}
      </nav>
    </div>
  </section>""",
    cta_title='Заказать розлив воды под вашим брендом',
    cta_text='Оставьте заявку — рассчитаем стоимость для вашего проекта в течение 1 рабочего дня.',
    cta_btn='Получить расчёт',
)

print('Страницы напитков созданы!')
