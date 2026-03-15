#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Генератор страниц сайта ms-bottrade.ru"""
import os

BASE = os.path.dirname(os.path.abspath(__file__))

NAV = """<header class="site-header" role="banner">
  <div class="header-inner">
    <a href="https://www.ms-bottrade.ru/" class="logo" aria-label="МС-Трейд — на главную">
      <img src="https://www.ms-bottrade.ru/wp-content/uploads/2025/09/group-17.png" alt="МС-Трейд — контрактный розлив напитков" width="38" height="38" loading="eager">
      <span class="logo-text">МС-<span>Трейд</span></span>
    </a>
    <nav aria-label="Основная навигация"><ul class="main-nav">
      <li><a href="https://www.ms-bottrade.ru/">Главная</a></li>
      <li><a href="https://www.ms-bottrade.ru/o-kompanii/" {active_company}>О компании</a></li>
      <li><a href="https://www.ms-bottrade.ru/uslugi/" {active_uslugi}>Услуги</a>
        <ul class="dropdown">
          <li><a href="https://www.ms-bottrade.ru/uslugi/kontraktnyj-rozliv/">Контрактный розлив</a></li>
          <li><a href="https://www.ms-bottrade.ru/uslugi/razrabotka-receptury/">Разработка рецептуры</a></li>
          <li><a href="https://www.ms-bottrade.ru/uslugi/rozliv-v-banki/">Розлив в банки</a></li>
          <li><a href="https://www.ms-bottrade.ru/uslugi/rozliv-v-pet/">Розлив в ПЭТ</a></li>
          <li><a href="https://www.ms-bottrade.ru/uslugi/rozliv-v-steklo/">Розлив в стекло</a></li>
          <li><a href="https://www.ms-bottrade.ru/uslugi/registraciya-brenda/">Регистрация бренда</a></li>
          <li><a href="https://www.ms-bottrade.ru/uslugi/syre-i-komplektuyushchie/">Сырьё и комплектующие</a></li>
        </ul>
      </li>
      <li><a href="https://www.ms-bottrade.ru/napitki/" {active_napitki}>Напитки</a>
        <ul class="dropdown">
          <li><a href="https://www.ms-bottrade.ru/napitki/energeticheskie-napitki/">Энергетики</a></li>
          <li><a href="https://www.ms-bottrade.ru/napitki/limonady/">Лимонады</a></li>
          <li><a href="https://www.ms-bottrade.ru/napitki/holodnye-chai/">Холодные чаи</a></li>
          <li><a href="https://www.ms-bottrade.ru/napitki/izotonoki/">Изотоники</a></li>
          <li><a href="https://www.ms-bottrade.ru/napitki/funkcionalnye-napitki/">Функциональные</a></li>
          <li><a href="https://www.ms-bottrade.ru/napitki/voda/">Вода</a></li>
        </ul>
      </li>
      <li><a href="https://www.ms-bottrade.ru/proizvodstvo/" {active_production}>Производство</a></li>
      <li><a href="https://www.ms-bottrade.ru/blog/" {active_blog}>Блог</a></li>
      <li><a href="https://www.ms-bottrade.ru/kontakty/" class="btn-header">Контакты</a></li>
    </ul></nav>
    <button class="burger" aria-label="Открыть меню" onclick="document.getElementById('mobileMenu').classList.toggle('open')">
      <span></span><span></span><span></span>
    </button>
  </div>
</header>
<div class="mobile-menu" id="mobileMenu" role="dialog" aria-label="Мобильное меню">
  <button class="mobile-close" onclick="document.getElementById('mobileMenu').classList.remove('open')" aria-label="Закрыть">×</button>
  <a href="https://www.ms-bottrade.ru/">Главная</a>
  <a href="https://www.ms-bottrade.ru/o-kompanii/">О компании</a>
  <span class="mobile-group-title">Услуги</span>
  <a href="https://www.ms-bottrade.ru/uslugi/kontraktnyj-rozliv/">Контрактный розлив</a>
  <a href="https://www.ms-bottrade.ru/uslugi/razrabotka-receptury/">Разработка рецептуры</a>
  <a href="https://www.ms-bottrade.ru/uslugi/rozliv-v-banki/">Розлив в банки</a>
  <a href="https://www.ms-bottrade.ru/uslugi/rozliv-v-pet/">Розлив в ПЭТ</a>
  <a href="https://www.ms-bottrade.ru/uslugi/rozliv-v-steklo/">Розлив в стекло</a>
  <a href="https://www.ms-bottrade.ru/uslugi/registraciya-brenda/">Регистрация бренда</a>
  <span class="mobile-group-title">Напитки</span>
  <a href="https://www.ms-bottrade.ru/napitki/energeticheskie-napitki/">Энергетики</a>
  <a href="https://www.ms-bottrade.ru/napitki/limonady/">Лимонады</a>
  <a href="https://www.ms-bottrade.ru/napitki/holodnye-chai/">Холодные чаи</a>
  <a href="https://www.ms-bottrade.ru/napitki/izotonoki/">Изотоники</a>
  <a href="https://www.ms-bottrade.ru/napitki/funkcionalnye-napitki/">Функциональные</a>
  <a href="https://www.ms-bottrade.ru/napitki/voda/">Вода</a>
  <a href="https://www.ms-bottrade.ru/proizvodstvo/">Производство</a>
  <a href="https://www.ms-bottrade.ru/blog/">Блог</a>
  <a href="https://www.ms-bottrade.ru/kontakty/">Контакты</a>
</div>"""

FOOTER = """<footer class="site-footer" role="contentinfo">
  <div class="footer-grid">
    <div class="footer-brand">
      <a href="https://www.ms-bottrade.ru/" class="logo">
        <img src="https://www.ms-bottrade.ru/wp-content/uploads/2025/09/group-17.png" alt="МС-Трейд логотип" width="34" height="34" loading="lazy">
        <span class="logo-text">МС-<span>Трейд</span></span>
      </a>
      <p>Контрактный розлив безалкогольных напитков под ключ. Производство в Пушкино, Московская область.</p>
      <div class="footer-contacts">
        <a href="tel:+79361417778">+7 936 141 77 78</a>
        <a href="mailto:info@ms-tradecompany.ru">info@ms-tradecompany.ru</a>
        <span style="font-size:13px;color:var(--color-text-muted)">Пушкино, 1-ый Некрасовский проезд, д.6</span>
      </div>
    </div>
    <div class="footer-col"><h4>Услуги</h4><ul>
      <li><a href="https://www.ms-bottrade.ru/uslugi/kontraktnyj-rozliv/">Контрактный розлив</a></li>
      <li><a href="https://www.ms-bottrade.ru/uslugi/razrabotka-receptury/">Разработка рецептуры</a></li>
      <li><a href="https://www.ms-bottrade.ru/uslugi/rozliv-v-banki/">Розлив в банки</a></li>
      <li><a href="https://www.ms-bottrade.ru/uslugi/rozliv-v-pet/">Розлив в ПЭТ</a></li>
      <li><a href="https://www.ms-bottrade.ru/uslugi/rozliv-v-steklo/">Розлив в стекло</a></li>
      <li><a href="https://www.ms-bottrade.ru/uslugi/registraciya-brenda/">Регистрация бренда</a></li>
    </ul></div>
    <div class="footer-col"><h4>Напитки</h4><ul>
      <li><a href="https://www.ms-bottrade.ru/napitki/energeticheskie-napitki/">Энергетики</a></li>
      <li><a href="https://www.ms-bottrade.ru/napitki/limonady/">Лимонады</a></li>
      <li><a href="https://www.ms-bottrade.ru/napitki/holodnye-chai/">Холодные чаи</a></li>
      <li><a href="https://www.ms-bottrade.ru/napitki/izotonoki/">Изотоники</a></li>
      <li><a href="https://www.ms-bottrade.ru/napitki/funkcionalnye-napitki/">Функциональные</a></li>
      <li><a href="https://www.ms-bottrade.ru/napitki/voda/">Вода</a></li>
    </ul></div>
    <div class="footer-col"><h4>Компания</h4><ul>
      <li><a href="https://www.ms-bottrade.ru/o-kompanii/">О компании</a></li>
      <li><a href="https://www.ms-bottrade.ru/proizvodstvo/">Производство</a></li>
      <li><a href="https://www.ms-bottrade.ru/blog/">Блог</a></li>
      <li><a href="https://www.ms-bottrade.ru/kontakty/">Контакты</a></li>
      <li><a href="https://www.ms-bottrade.ru/politika-konfidencialnosti/">Политика конфиденциальности</a></li>
    </ul></div>
  </div>
  <div class="footer-bottom">
    <p>© 2025 МС-Трейд. Все права защищены. Контрактный розлив безалкогольных напитков.</p>
    <div class="footer-certs"><span class="cert-badge">ISO</span><span class="cert-badge">HACCP</span></div>
  </div>
</footer>
<script>
document.querySelectorAll('.faq-question').forEach(btn=>{
  btn.addEventListener('click',()=>{
    const item=btn.closest('.faq-item');
    const isOpen=item.classList.contains('open');
    document.querySelectorAll('.faq-item').forEach(i=>i.classList.remove('open'));
    if(!isOpen){item.classList.add('open');btn.setAttribute('aria-expanded','true');}
    else{btn.setAttribute('aria-expanded','false');}
  });
});
</script>"""

ORG_SCHEMA = """{
      "@type": ["Organization", "LocalBusiness"],
      "@id": "https://www.ms-bottrade.ru/#organization",
      "name": "МС-Трейд",
      "alternateName": "MS-Bottrade",
      "url": "https://www.ms-bottrade.ru/",
      "logo": "https://www.ms-bottrade.ru/wp-content/uploads/2025/09/group-17.png",
      "description": "Контрактный розлив безалкогольных напитков под ключ.",
      "telephone": "+7-936-141-77-78",
      "email": "info@ms-tradecompany.ru",
      "address": {
        "@type": "PostalAddress",
        "streetAddress": "1-ый Некрасовский проезд, д.6",
        "addressLocality": "Пушкино",
        "addressRegion": "Московская область",
        "addressCountry": "RU"
      },
      "areaServed": {"@type": "Country", "name": "Россия"},
      "priceRange": "$$",
      "openingHours": "Mo-Fr 09:00-18:00"
    }"""

CTA_FORM = """<div class="cta-block">
        <h2 id="cta-title">{cta_title}</h2>
        <p>{cta_text}</p>
        <form class="cta-form" action="https://www.ms-bottrade.ru/send/" method="POST" novalidate>
          <input type="text" name="name" placeholder="Ваше имя" autocomplete="name" required aria-label="Ваше имя">
          <input type="tel" name="phone" placeholder="+7 (___) ___-__-__" autocomplete="tel" required aria-label="Телефон">
          <input type="email" name="email" placeholder="Email" autocomplete="email" aria-label="Email">
          <button type="submit" class="btn-primary">{cta_btn}</button>
        </form>
        <p class="cta-note">Нажимая кнопку, вы соглашаетесь с <a href="https://www.ms-bottrade.ru/politika-konfidencialnosti/">политикой конфиденциальности</a>.</p>
      </div>"""

def breadcrumbs_html(items):
    lis = []
    for i, (name, url) in enumerate(items, 1):
        pos = i
        is_last = (i == len(items))
        if is_last:
            lis.append(f'<li class="breadcrumbs__item breadcrumbs__item--current" itemprop="itemListElement" itemscope itemtype="https://schema.org/ListItem"><span itemprop="name">{name}</span><meta itemprop="position" content="{pos}"></li>')
        else:
            lis.append(f'<li class="breadcrumbs__item" itemprop="itemListElement" itemscope itemtype="https://schema.org/ListItem"><a href="{url}" itemprop="item"><span itemprop="name">{name}</span></a><meta itemprop="position" content="{pos}"></li>')
            lis.append('<li class="breadcrumbs__sep" aria-hidden="true">›</li>')
    return '\n      '.join(lis)

def breadcrumbs_schema(items):
    elems = []
    for i, (name, url) in enumerate(items, 1):
        elems.append(f'{{"@type":"ListItem","position":{i},"name":"{name}","item":"{url}"}}')
    return '[' + ','.join(elems) + ']'

def faq_html(pairs):
    items = []
    for q, a in pairs:
        items.append(f"""<div class="faq-item">
          <button class="faq-question" aria-expanded="false">{q}<span class="arrow" aria-hidden="true">+</span></button>
          <div class="faq-answer"><p>{a}</p></div>
        </div>""")
    return '\n        '.join(items)

def links_hub(links):
    items = []
    for icon, label, url in links:
        items.append(f'<a href="{url}" class="link-pill"><span class="icon" aria-hidden="true">{icon}</span> {label}</a>')
    return '\n        '.join(items)

def steps_html(steps):
    items = []
    for i, (title, text) in enumerate(steps, 1):
        items.append(f'<div class="step"><div class="step__num">0{i}</div><h3 class="step__title">{title}</h3><p class="step__text">{text}</p></div>')
    return '\n        '.join(items)

def features_html(features):
    items = []
    for icon, title, text in features:
        items.append(f'<div class="feature-item"><div class="feature-item__icon" aria-hidden="true">{icon}</div><div><div class="feature-item__title">{title}</div><p class="feature-item__text">{text}</p></div></div>')
    return '\n        '.join(items)

def page(filename, title, desc, canonical, og_image, active_section,
         breadcrumb_items, schema_extra, hero_badge, h1, hero_desc,
         hero_stats, body_html, cta_title, cta_text, cta_btn):

    active = dict(active_company='', active_uslugi='', active_napitki='', active_production='', active_blog='')
    if active_section:
        active[f'active_{active_section}'] = 'class="active"'

    nav = NAV.format(**active)

    bc_html = breadcrumbs_html(breadcrumb_items)
    bc_schema = breadcrumbs_schema(breadcrumb_items)

    stats_html = ''
    for val, label in hero_stats:
        stats_html += f'<div class="hero-stat"><strong>{val}</strong><span>{label}</span></div>\n      '

    cta = CTA_FORM.format(cta_title=cta_title, cta_text=cta_text, cta_btn=cta_btn)

    html = f"""<!DOCTYPE html>
<html lang="ru" prefix="og: https://ogp.me/ns#">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{title}</title>
  <meta name="description" content="{desc}">
  <link rel="canonical" href="{canonical}">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{desc}">
  <meta property="og:type" content="website">
  <meta property="og:url" content="{canonical}">
  <meta property="og:image" content="{og_image}">
  <meta property="og:locale" content="ru_RU">
  <meta property="og:site_name" content="МС-Трейд">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{title}">
  <meta name="twitter:description" content="{desc}">
  <link rel="stylesheet" href="styles.css">
  <script type="application/ld+json">
  {{
    "@context": "https://schema.org",
    "@graph": [
      {ORG_SCHEMA},
      {{
        "@type": "WebPage",
        "url": "{canonical}",
        "name": "{title}",
        "isPartOf": {{"@id": "https://www.ms-bottrade.ru/#organization"}},
        "breadcrumb": {{
          "@type": "BreadcrumbList",
          "itemListElement": {bc_schema}
        }}
      }}{schema_extra}
    ]
  }}
  </script>
</head>
<body>
{nav}
<div class="breadcrumbs-wrap">
  <nav aria-label="Хлебные крошки">
    <ol class="breadcrumbs__list" itemscope itemtype="https://schema.org/BreadcrumbList">
      {bc_html}
    </ol>
  </nav>
</div>
<main id="main-content">
  <section class="page-hero" aria-labelledby="page-title">
    <div class="badge">{hero_badge}</div>
    <h1 id="page-title">{h1}</h1>
    <p>{hero_desc}</p>
    <div class="hero-stats">
      {stats_html}
    </div>
  </section>
  {body_html}
  <section class="section section--alt" aria-labelledby="cta-title">
    <div class="container">
      {cta}
    </div>
  </section>
</main>
{FOOTER}
</body>
</html>"""
    path = os.path.join(BASE, filename)
    with open(path, 'w', encoding='utf-8') as f:
        f.write(html)
    print(f'✓ {filename}')


# ══════════════════════════════════════════════
# 1. РАЗРАБОТКА РЕЦЕПТУРЫ
# ══════════════════════════════════════════════
page(
    filename='razrabotka-receptury.html',
    title='Разработка рецептуры напитка под заказ — МС-Трейд',
    desc='Разработка уникальной рецептуры напитка под ваш бренд. Лаборатория МС-Трейд: энергетики, лимонады, чаи, изотоники. Пробные образцы, сертификация.',
    canonical='https://www.ms-bottrade.ru/uslugi/razrabotka-receptury/',
    og_image='https://www.ms-bottrade.ru/wp-content/uploads/og-recipe.jpg',
    active_section='uslugi',
    breadcrumb_items=[
        ('Главная','https://www.ms-bottrade.ru/'),
        ('Услуги','https://www.ms-bottrade.ru/uslugi/'),
        ('Разработка рецептуры','https://www.ms-bottrade.ru/uslugi/razrabotka-receptury/'),
    ],
    schema_extra=''',
      {
        "@type": "Service",
        "name": "Разработка рецептуры напитка",
        "description": "Создание уникальной рецептуры безалкогольного напитка под бренд заказчика. Пробные образцы, подбор ингредиентов, сертификация.",
        "provider": {"@id": "https://www.ms-bottrade.ru/#organization"},
        "serviceType": "Разработка рецептуры напитка"
      }''',
    hero_badge='Лаборатория напитков',
    h1='Разработка рецептуры напитка <em>под ваш бренд</em>',
    hero_desc='Создадим уникальный вкус с нуля или адаптируем вашу рецептуру. Российская и импортная ароматика, натуральные ингредиенты, пробные образцы на утверждение.',
    hero_stats=[('от 2 нед.','Первые образцы'),('ISO','Сертификат'),('HACCP','Безопасность'),('100%','Уникальность рецепта')],
    body_html=f"""
  <section class="section" aria-labelledby="what-title">
    <div class="container">
      <header class="section-header">
        <h2 class="section-title" id="what-title">Что входит в разработку рецептуры</h2>
        <p class="section-lead">Полный комплекс лабораторных работ — от концепции вкуса до финального рецепта.</p>
      </header>
      <div class="features-list">
        {features_html([
            ('🎯','Разработка концепции вкуса','Анализируем ваш бренд, целевую аудиторию и рыночные тренды. Предлагаем 2–3 вкусовых направления.'),
            ('🧪','Лабораторные образцы','Готовим пробные партии с использованием российской и импортной ароматики высокого качества.'),
            ('✅','Утверждение и доработка','Дегустация, сбор обратной связи, корректировка рецептуры до полного соответствия вашим ожиданиям.'),
            ('📋','Технологическая документация','Разрабатываем ТУ (технические условия), технологическую инструкцию и рецептурный лист.'),
            ('🔬','Анализ состава','Лабораторный анализ готового образца, проверка соответствия ГОСТ и техрегламентам.'),
            ('🛡️','Декларация соответствия','Помогаем получить декларацию для легального выпуска продукта на рынок России.'),
        ])}
      </div>
    </div>
  </section>

  <section class="section section--alt" aria-labelledby="steps-title">
    <div class="container">
      <header class="section-header center">
        <h2 class="section-title" id="steps-title">Этапы разработки рецептуры напитка</h2>
      </header>
      <div class="steps">
        {steps_html([
            ('Бриф и техзадание','Заполняете анкету: категория напитка, вкус, целевая аудитория, пожелания по составу.'),
            ('Концепция и ингредиенты','Наши технологи предлагают вкусовые направления и подбирают ингредиенты.'),
            ('Лабораторные образцы','Готовим первые пробные образцы (обычно 2–3 варианта) для дегустации.'),
            ('Дегустация и правки','Вы оцениваете образцы и даёте обратную связь. Дорабатываем рецептуру.'),
            ('Утверждение рецептуры','Фиксируем финальный рецепт, готовим технологическую документацию.'),
        ])}
      </div>
    </div>
  </section>

  <section class="section" aria-labelledby="drinks-title">
    <div class="container">
      <header class="section-header">
        <h2 class="section-title" id="drinks-title">Для каких напитков разрабатываем рецептуру</h2>
        <p class="section-lead">Работаем со всеми категориями безалкогольных напитков.</p>
      </header>
      <nav class="links-hub" aria-label="Категории напитков">
        {links_hub([
            ('⚡','Энергетические напитки','https://www.ms-bottrade.ru/napitki/energeticheskie-napitki/'),
            ('🍋','Лимонады','https://www.ms-bottrade.ru/napitki/limonady/'),
            ('🍵','Холодные чаи','https://www.ms-bottrade.ru/napitki/holodnye-chai/'),
            ('💧','Изотоники','https://www.ms-bottrade.ru/napitki/izotonoki/'),
            ('💊','Функциональные напитки','https://www.ms-bottrade.ru/napitki/funkcionalnye-napitki/'),
            ('🌊','Вода','https://www.ms-bottrade.ru/napitki/voda/'),
        ])}
      </nav>
    </div>
  </section>

  <section class="section section--alt" aria-labelledby="faq-title">
    <div class="container">
      <header class="section-header center">
        <h2 class="section-title" id="faq-title">Вопросы и ответы</h2>
      </header>
      <div class="faq">
        {faq_html([
            ('Сколько времени занимает разработка рецептуры?','От 2 недель до 1,5 месяцев в зависимости от сложности продукта и количества итераций. Первые образцы готовы через 2 недели после утверждения ТЗ.'),
            ('Можно работать с нашей собственной рецептурой?','Да. Мы адаптируем вашу рецептуру под наше производство, при необходимости заменяя недоступные ингредиенты на аналоги без потери вкуса.'),
            ('Рецептура останется нашей собственностью?','Да. Разработанная рецептура является вашей интеллектуальной собственностью. Мы подписываем NDA и не передаём рецептуру третьим лицам.'),
            ('Сколько образцов вы готовите?','В стандартной процедуре — 2–3 варианта на первом этапе. При необходимости — больше итераций до достижения идеального результата.'),
            ('Входит ли разработка рецептуры в стоимость производства?','Уточняйте условия у менеджера — в ряде случаев стоимость разработки включается в производственный контракт при заказе достаточного объёма.'),
        ])}
      </div>
    </div>
  </section>

  <section class="section" aria-labelledby="links-title">
    <div class="container">
      <header class="section-header">
        <h2 class="section-title" id="links-title">Связанные услуги</h2>
      </header>
      <nav class="links-hub" aria-label="Связанные услуги">
        {links_hub([
            ('🏭','Контрактный розлив','https://www.ms-bottrade.ru/uslugi/kontraktnyj-rozliv/'),
            ('🥫','Розлив в банки','https://www.ms-bottrade.ru/uslugi/rozliv-v-banki/'),
            ('🧴','Розлив в ПЭТ','https://www.ms-bottrade.ru/uslugi/rozliv-v-pet/'),
            ('🍶','Розлив в стекло','https://www.ms-bottrade.ru/uslugi/rozliv-v-steklo/'),
            ('™️','Регистрация бренда','https://www.ms-bottrade.ru/uslugi/registraciya-brenda/'),
        ])}
      </nav>
    </div>
  </section>""",
    cta_title='Обсудим рецептуру вашего напитка',
    cta_text='Расскажите о вашей идее — наши технологи свяжутся в течение 1 рабочего дня и предложат варианты вкусов.',
    cta_btn='Обсудить рецептуру',
)

# ══════════════════════════════════════════════
# 2. РОЗЛИВ В БАНКИ
# ══════════════════════════════════════════════
page(
    filename='rozliv-v-banki.html',
    title='Розлив напитков в алюминиевые банки — МС-Трейд',
    desc='Контрактный розлив напитков в алюминиевые банки 0,20–0,5 л под вашим брендом. Энергетики, лимонады, изотоники. ISO, HACCP. Доставка по России.',
    canonical='https://www.ms-bottrade.ru/uslugi/rozliv-v-banki/',
    og_image='https://www.ms-bottrade.ru/wp-content/uploads/og-cans.jpg',
    active_section='uslugi',
    breadcrumb_items=[
        ('Главная','https://www.ms-bottrade.ru/'),
        ('Услуги','https://www.ms-bottrade.ru/uslugi/'),
        ('Розлив в алюминиевые банки','https://www.ms-bottrade.ru/uslugi/rozliv-v-banki/'),
    ],
    schema_extra=''',
      {
        "@type": "Service",
        "name": "Розлив напитков в алюминиевые банки",
        "description": "Контрактный розлив безалкогольных напитков в алюминиевые банки 0,20 л, 0,33 л, 0,5 л под брендом заказчика.",
        "provider": {"@id": "https://www.ms-bottrade.ru/#organization"},
        "serviceType": "Розлив напитков в алюминиевые банки"
      }''',
    hero_badge='Алюминиевые банки',
    h1='Розлив напитков в <em>алюминиевые банки</em> под заказ',
    hero_desc='Контрактный розлив в банки 0,20 л, 0,33 л и 0,5 л под вашим брендом. Современное автоматизированное оборудование, сертификаты ISO и HACCP.',
    hero_stats=[('0,20 л','Мини-формат'),('0,33 л','Стандарт'),('0,50 л','Увеличенный'),('ISO + HACCP','Сертификаты')],
    body_html=f"""
  <section class="section" aria-labelledby="adv-title">
    <div class="container">
      <header class="section-header">
        <h2 class="section-title" id="adv-title">Преимущества алюминиевой банки</h2>
        <p class="section-lead">Банка — оптимальная тара для газированных напитков и энергетиков.</p>
      </header>
      <div class="features-list">
        {features_html([
            ('🛡️','Защита продукта','Алюминий не пропускает свет и кислород — напиток дольше сохраняет вкус и аромат.'),
            ('⚡','Быстрое охлаждение','Тонкие стенки алюминия позволяют напитку быстро охлаждаться в холодильнике.'),
            ('🎨','Яркий дизайн','360° печати на поверхности — полноцветная графика без ограничений по дизайну.'),
            ('♻️','Экологичность','Алюминий — самый перерабатываемый упаковочный материал в мире.'),
            ('📦','Удобная транспортировка','Лёгкость и герметичность снижают транспортные расходы и потери при доставке.'),
            ('💰','Высокая воспринимаемая ценность','Покупатели воспринимают напиток в банке как более премиальный продукт.'),
        ])}
      </div>
    </div>
  </section>

  <section class="section section--alt" aria-labelledby="sizes-title">
    <div class="container">
      <header class="section-header center">
        <h2 class="section-title" id="sizes-title">Доступные объёмы банок</h2>
        <p class="section-lead">Три формата под разные задачи и целевые аудитории.</p>
      </header>
      <div class="cards-grid">
        <div class="card">
          <div class="card__icon" aria-hidden="true">🥫</div>
          <h3 class="card__title">0,20 л — Мини</h3>
          <p class="card__text">Компактный формат для премиального сегмента, мероприятий и подарочных наборов. Идеален для функциональных напитков и энергетиков с высокой концентрацией.</p>
        </div>
        <div class="card">
          <div class="card__icon" aria-hidden="true">🥫</div>
          <h3 class="card__title">0,33 л — Стандарт</h3>
          <p class="card__text">Классический объём для розничных магазинов и HoReCa. Оптимальное сочетание цены и объёма. Подходит для большинства категорий газированных напитков.</p>
        </div>
        <div class="card">
          <div class="card__icon" aria-hidden="true">🥫</div>
          <h3 class="card__title">0,50 л — Увеличенный</h3>
          <p class="card__text">Популярный формат для энергетиков и изотоников. Высокий спрос у молодой аудитории. Хорошо подходит для маркетплейсов и спортивных магазинов.</p>
        </div>
      </div>
    </div>
  </section>

  <section class="section" aria-labelledby="drinks-title">
    <div class="container">
      <header class="section-header">
        <h2 class="section-title" id="drinks-title">Какие напитки разливаем в банки</h2>
      </header>
      <nav class="links-hub" aria-label="Напитки в банках">
        {links_hub([
            ('⚡','Энергетические напитки','https://www.ms-bottrade.ru/napitki/energeticheskie-napitki/'),
            ('🍋','Лимонады','https://www.ms-bottrade.ru/napitki/limonady/'),
            ('💧','Изотоники','https://www.ms-bottrade.ru/napitki/izotonoki/'),
            ('🍵','Холодные чаи','https://www.ms-bottrade.ru/napitki/holodnye-chai/'),
            ('💊','Функциональные напитки','https://www.ms-bottrade.ru/napitki/funkcionalnye-napitki/'),
        ])}
      </nav>
    </div>
  </section>

  <section class="section section--alt" aria-labelledby="faq-title">
    <div class="container">
      <header class="section-header center">
        <h2 class="section-title" id="faq-title">Вопросы и ответы</h2>
      </header>
      <div class="faq">
        {faq_html([
            ('Какой минимальный тираж для розлива в банки?','Минимальный объём зависит от типа напитка и банки. Уточняйте у менеджера — мы работаем в том числе с небольшими стартовыми партиями для тестирования рынка.'),
            ('Нанесение этикетки входит в услугу?','Да. Мы наносим вашу этикетку (слив-этикетка или печать на банке) в рамках производственного процесса. Требования к макету предоставим.'),
            ('Каков срок производства партии?','В среднем 3–4 недели после утверждения образца и поступления предоплаты. Точный срок зависит от объёма и загрузки линии.'),
            ('Какой контроль качества при розливе?','Контроль на каждом этапе: входной контроль сырья, проверка тары, контроль при розливе и выходной контроль готовой продукции по HACCP.'),
            ('Вы доставляете готовую продукцию?','Да. Доставляем ЖД-вагонами, автотранспортом и контейнерами по всей России, в том числе до РЦ торговых сетей.'),
        ])}
      </div>
    </div>
  </section>

  <section class="section" aria-labelledby="links-title">
    <div class="container">
      <header class="section-header">
        <h2 class="section-title" id="links-title">Связанные услуги</h2>
      </header>
      <nav class="links-hub" aria-label="Связанные услуги">
        {links_hub([
            ('🏭','Контрактный розлив','https://www.ms-bottrade.ru/uslugi/kontraktnyj-rozliv/'),
            ('🧪','Разработка рецептуры','https://www.ms-bottrade.ru/uslugi/razrabotka-receptury/'),
            ('🧴','Розлив в ПЭТ','https://www.ms-bottrade.ru/uslugi/rozliv-v-pet/'),
            ('🍶','Розлив в стекло','https://www.ms-bottrade.ru/uslugi/rozliv-v-steklo/'),
            ('™️','Регистрация бренда','https://www.ms-bottrade.ru/uslugi/registraciya-brenda/'),
        ])}
      </nav>
    </div>
  </section>""",
    cta_title='Заказать розлив в алюминиевые банки',
    cta_text='Оставьте заявку — рассчитаем стоимость и сроки для вашего проекта в течение 1 рабочего дня.',
    cta_btn='Получить расчёт',
)

# ══════════════════════════════════════════════
# 3. РОЗЛИВ В ПЭТ
# ══════════════════════════════════════════════
page(
    filename='rozliv-v-pet.html',
    title='Розлив напитков в ПЭТ-бутылки под заказ — МС-Трейд',
    desc='Контрактный розлив напитков в ПЭТ-бутылки 0,5 л и 1,2 л под вашим брендом. Вода, чаи, лимонады. ISO, HACCP. Доставка по всей России.',
    canonical='https://www.ms-bottrade.ru/uslugi/rozliv-v-pet/',
    og_image='https://www.ms-bottrade.ru/wp-content/uploads/og-pet.jpg',
    active_section='uslugi',
    breadcrumb_items=[
        ('Главная','https://www.ms-bottrade.ru/'),
        ('Услуги','https://www.ms-bottrade.ru/uslugi/'),
        ('Розлив в ПЭТ-бутылки','https://www.ms-bottrade.ru/uslugi/rozliv-v-pet/'),
    ],
    schema_extra=''',
      {
        "@type": "Service",
        "name": "Розлив напитков в ПЭТ-бутылки",
        "description": "Контрактный розлив безалкогольных напитков в ПЭТ-бутылки 0,5 л и 1,2 л под брендом заказчика.",
        "provider": {"@id": "https://www.ms-bottrade.ru/#organization"},
        "serviceType": "Розлив напитков в ПЭТ"
      }''',
    hero_badge='ПЭТ-упаковка',
    h1='Розлив напитков в <em>ПЭТ-бутылки</em> под вашим брендом',
    hero_desc='Экономичный и практичный розлив в ПЭТ 0,5 л и 1,2 л. Оптимально для воды, холодных чаёв, лимонадов и изотоников. ISO, HACCP.',
    hero_stats=[('0,50 л','Стандарт'),('1,20 л','Большой формат'),('ISO','Сертификат'),('HACCP','Безопасность')],
    body_html=f"""
  <section class="section" aria-labelledby="adv-title">
    <div class="container">
      <header class="section-header">
        <h2 class="section-title" id="adv-title">Преимущества ПЭТ-упаковки</h2>
        <p class="section-lead">ПЭТ — самая распространённая тара для напитков масс-маркета.</p>
      </header>
      <div class="features-list">
        {features_html([
            ('💰','Низкая себестоимость','ПЭТ значительно дешевле банки и стекла, что позволяет предложить конкурентную цену на полке.'),
            ('⚖️','Лёгкий вес','Существенно снижает транспортные расходы при доставке по России.'),
            ('🔄','Большой объём','Формат 1,2 л идеален для домашнего потребления и закупок на несколько дней.'),
            ('🛒','Массовая узнаваемость','Покупатель привычен к ПЭТ-бутылке — высокая конверсия на полке магазина.'),
            ('📐','Удобство хранения','Компактная форма, удобно ставить в холодильник и брать с собой.'),
            ('🌿','Recyclable','ПЭТ полностью подлежит переработке, что важно для экологически осознанных брендов.'),
        ])}
      </div>
    </div>
  </section>

  <section class="section section--alt" aria-labelledby="sizes-title">
    <div class="container">
      <header class="section-header center">
        <h2 class="section-title" id="sizes-title">Форматы ПЭТ-бутылок</h2>
      </header>
      <div class="cards-grid cards-grid--2">
        <div class="card">
          <div class="card__icon" aria-hidden="true">🧴</div>
          <h3 class="card__title">0,5 л — Стандартный</h3>
          <p class="card__text">Самый популярный формат для розничных магазинов, кафе, вендинговых автоматов и маркетплейсов. Идеально для воды, лимонадов и изотоников на один приём.</p>
        </div>
        <div class="card">
          <div class="card__icon" aria-hidden="true">🧴</div>
          <h3 class="card__title">1,2 л — Семейный</h3>
          <p class="card__text">Формат для домашнего потребления и офисов. Выгодная цена за литр, высокая маржинальность для торговых сетей. Популярен для воды и холодных чаёв.</p>
        </div>
      </div>
    </div>
  </section>

  <section class="section" aria-labelledby="drinks-title">
    <div class="container">
      <header class="section-header">
        <h2 class="section-title" id="drinks-title">Напитки, которые разливаем в ПЭТ</h2>
      </header>
      <nav class="links-hub" aria-label="Напитки в ПЭТ">
        {links_hub([
            ('🌊','Вода','https://www.ms-bottrade.ru/napitki/voda/'),
            ('🍵','Холодные чаи','https://www.ms-bottrade.ru/napitki/holodnye-chai/'),
            ('🍋','Лимонады','https://www.ms-bottrade.ru/napitki/limonady/'),
            ('💧','Изотоники','https://www.ms-bottrade.ru/napitki/izotonoki/'),
            ('💊','Функциональные напитки','https://www.ms-bottrade.ru/napitki/funkcionalnye-napitki/'),
        ])}
      </nav>
    </div>
  </section>

  <section class="section section--alt" aria-labelledby="faq-title">
    <div class="container">
      <header class="section-header center">
        <h2 class="section-title" id="faq-title">Вопросы и ответы</h2>
      </header>
      <div class="faq">
        {faq_html([
            ('Какой минимальный тираж для розлива в ПЭТ?','Уточняйте у менеджера — зависит от объёма бутылки и типа напитка. Работаем в том числе с небольшими партиями для старта.'),
            ('Предоставляете ли вы бутылки и крышки?','Да. Мы закупаем ПЭТ-преформы, производим выдув бутылок на собственной линии и обеспечиваем полную комплектацию.'),
            ('Можно нанести этикетку нашего дизайна?','Да. Поклейка самоклеящейся этикетки или использование термоусадочной гильзы — оба варианта доступны. Требования к макету предоставим.'),
            ('Сроки производства?','В среднем 3–4 недели после утверждения образца и внесения предоплаты. Уточняется индивидуально.'),
            ('Вы осуществляете доставку по России?','Да. Доставляем автотранспортом, ЖД и контейнерами по всей России, включая доставку до РЦ.'),
        ])}
      </div>
    </div>
  </section>

  <section class="section" aria-labelledby="links-title">
    <div class="container">
      <header class="section-header">
        <h2 class="section-title" id="links-title">Связанные услуги</h2>
      </header>
      <nav class="links-hub" aria-label="Связанные услуги">
        {links_hub([
            ('🏭','Контрактный розлив','https://www.ms-bottrade.ru/uslugi/kontraktnyj-rozliv/'),
            ('🧪','Разработка рецептуры','https://www.ms-bottrade.ru/uslugi/razrabotka-receptury/'),
            ('🥫','Розлив в банки','https://www.ms-bottrade.ru/uslugi/rozliv-v-banki/'),
            ('🍶','Розлив в стекло','https://www.ms-bottrade.ru/uslugi/rozliv-v-steklo/'),
        ])}
      </nav>
    </div>
  </section>""",
    cta_title='Заказать розлив в ПЭТ-бутылки',
    cta_text='Оставьте заявку — рассчитаем стоимость и сроки для вашего проекта в течение 1 рабочего дня.',
    cta_btn='Получить расчёт',
)

# ══════════════════════════════════════════════
# 4. РОЗЛИВ В СТЕКЛО
# ══════════════════════════════════════════════
page(
    filename='rozliv-v-steklo.html',
    title='Розлив напитков в стеклянные бутылки — МС-Трейд',
    desc='Контрактный розлив напитков в стеклянные бутылки 0,33 и 0,5 л под вашим брендом. Премиум-сегмент, HoReCa. Холодные чаи, лимонады, вода. ISO, HACCP.',
    canonical='https://www.ms-bottrade.ru/uslugi/rozliv-v-steklo/',
    og_image='https://www.ms-bottrade.ru/wp-content/uploads/og-glass.jpg',
    active_section='uslugi',
    breadcrumb_items=[
        ('Главная','https://www.ms-bottrade.ru/'),
        ('Услуги','https://www.ms-bottrade.ru/uslugi/'),
        ('Розлив в стеклянные бутылки','https://www.ms-bottrade.ru/uslugi/rozliv-v-steklo/'),
    ],
    schema_extra=''',
      {
        "@type": "Service",
        "name": "Розлив напитков в стеклянные бутылки",
        "description": "Контрактный розлив напитков в стеклянные бутылки 0,33 л и 0,5 л для премиального сегмента и HoReCa.",
        "provider": {"@id": "https://www.ms-bottrade.ru/#organization"},
        "serviceType": "Розлив напитков в стекло"
      }''',
    hero_badge='Премиум-упаковка',
    h1='Розлив напитков в <em>стеклянные бутылки</em> под заказ',
    hero_desc='Премиальный формат для имиджевых брендов и HoReCa. Стекло 0,33 л и 0,5 л — высокая привлекательность на полке и натуральное восприятие продукта.',
    hero_stats=[('0,33 л','Классика HoReCa'),('0,50 л','Премиум формат'),('ISO','Сертификат'),('HACCP','Безопасность')],
    body_html=f"""
  <section class="section" aria-labelledby="adv-title">
    <div class="container">
      <header class="section-header">
        <h2 class="section-title" id="adv-title">Преимущества стеклянной бутылки</h2>
        <p class="section-lead">Стекло — выбор брендов, которые хотят ассоциироваться с качеством и натуральностью.</p>
      </header>
      <div class="features-list">
        {features_html([
            ('✨','Премиальный имидж','Стеклянная бутылка воспринимается покупателем как более качественный и дорогой продукт.'),
            ('🌿','Сохранение вкуса','Стекло химически инертно и не взаимодействует с содержимым — вкус и аромат сохраняются полностью.'),
            ('♻️','Экологичность','Стекло перерабатывается многократно без потери качества. Важно для eco-friendly брендов.'),
            ('🎨','Дизайн без ограничений','Матовая поверхность, цветное стекло, рельефное тиснение, этикетка — широкие возможности брендинга.'),
            ('🍽️','HoReCa-сегмент','Рестораны и отели предпочитают стекло — более высокая цена продажи и статусность.'),
            ('🔬','Натуральное восприятие','Покупатели доверяют продуктам в стекле больше — ассоциация с натуральным и полезным.'),
        ])}
      </div>
    </div>
  </section>

  <section class="section section--alt" aria-labelledby="drinks-title">
    <div class="container">
      <header class="section-header">
        <h2 class="section-title" id="drinks-title">Напитки, которые разливаем в стекло</h2>
      </header>
      <nav class="links-hub" aria-label="Напитки в стекле">
        {links_hub([
            ('🍵','Холодные чаи','https://www.ms-bottrade.ru/napitki/holodnye-chai/'),
            ('🍋','Лимонады','https://www.ms-bottrade.ru/napitki/limonady/'),
            ('🌊','Вода','https://www.ms-bottrade.ru/napitki/voda/'),
            ('💊','Функциональные напитки','https://www.ms-bottrade.ru/napitki/funkcionalnye-napitki/'),
        ])}
      </nav>
    </div>
  </section>

  <section class="section" aria-labelledby="faq-title">
    <div class="container">
      <header class="section-header center">
        <h2 class="section-title" id="faq-title">Вопросы и ответы</h2>
      </header>
      <div class="faq">
        {faq_html([
            ('Какой минимальный тираж для розлива в стекло?','Уточняйте у менеджера — тираж зависит от объёма бутылки и типа напитка.'),
            ('Вы предоставляете стеклянные бутылки?','Да. Мы закупаем стеклотару у проверенных поставщиков. Возможен заказ бутылки вашей уникальной формы (обсуждается индивидуально).'),
            ('Какой вид этикетки используется для стекла?','Самоклеящаяся этикетка или термоусадочная гильза. Возможна печать на бутылке при заказе большой партии. Требования к макету предоставим.'),
            ('Как упаковывается готовая продукция?','Бутылки укладываются в картонные короба или специальные ложементы. Обсуждаем формат упаковки индивидуально под ваши требования.'),
            ('Вы осуществляете доставку?','Да. Доставляем по всей России с учётом хрупкости груза — соответствующая упаковка и транспортировка.'),
        ])}
      </div>
    </div>
  </section>

  <section class="section section--alt" aria-labelledby="links-title">
    <div class="container">
      <header class="section-header">
        <h2 class="section-title" id="links-title">Связанные услуги</h2>
      </header>
      <nav class="links-hub" aria-label="Связанные услуги">
        {links_hub([
            ('🏭','Контрактный розлив','https://www.ms-bottrade.ru/uslugi/kontraktnyj-rozliv/'),
            ('🧪','Разработка рецептуры','https://www.ms-bottrade.ru/uslugi/razrabotka-receptury/'),
            ('🥫','Розлив в банки','https://www.ms-bottrade.ru/uslugi/rozliv-v-banki/'),
            ('🧴','Розлив в ПЭТ','https://www.ms-bottrade.ru/uslugi/rozliv-v-pet/'),
        ])}
      </nav>
    </div>
  </section>""",
    cta_title='Заказать розлив в стеклянные бутылки',
    cta_text='Оставьте заявку — рассчитаем стоимость для вашего проекта в течение 1 рабочего дня.',
    cta_btn='Получить расчёт',
)

# ══════════════════════════════════════════════
# 5. РЕГИСТРАЦИЯ БРЕНДА
# ══════════════════════════════════════════════
page(
    filename='registraciya-brenda.html',
    title='Регистрация бренда напитков под ключ — МС-Трейд',
    desc='Помогаем зарегистрировать торговую марку напитка, разработать дизайн упаковки и получить все сертификаты. Полное сопровождение от МС-Трейд.',
    canonical='https://www.ms-bottrade.ru/uslugi/registraciya-brenda/',
    og_image='https://www.ms-bottrade.ru/wp-content/uploads/og-brand.jpg',
    active_section='uslugi',
    breadcrumb_items=[
        ('Главная','https://www.ms-bottrade.ru/'),
        ('Услуги','https://www.ms-bottrade.ru/uslugi/'),
        ('Регистрация бренда','https://www.ms-bottrade.ru/uslugi/registraciya-brenda/'),
    ],
    schema_extra=''',
      {
        "@type": "Service",
        "name": "Регистрация бренда напитков",
        "description": "Помощь в регистрации торговой марки напитка, разработке дизайна упаковки и получении декларации соответствия.",
        "provider": {"@id": "https://www.ms-bottrade.ru/#organization"},
        "serviceType": "Регистрация бренда напитков"
      }''',
    hero_badge='Бренд под ключ',
    h1='Регистрация бренда напитков — <em>помощь под ключ</em>',
    hero_desc='Помогаем зарегистрировать торговую марку, разработать дизайн упаковки и получить все необходимые документы для выхода напитка на рынок.',
    hero_stats=[('Роспатент','Официальная регистрация'),('Декларация','Соответствия ТР ТС'),('Дизайн','Этикетки'),('Поддержка','На всех этапах')],
    body_html=f"""
  <section class="section" aria-labelledby="what-title">
    <div class="container">
      <header class="section-header">
        <h2 class="section-title" id="what-title">Что входит в услугу регистрации бренда</h2>
      </header>
      <div class="features-list">
        {features_html([
            ('🔍','Проверка уникальности названия','Поиск по базам Роспатента — убедимся, что ваше название не занято.'),
            ('📝','Подача заявки в Роспатент','Подготовка и подача документов для регистрации товарного знака.'),
            ('🎨','Разработка дизайна этикетки','Создание дизайна упаковки, соответствующего требованиям маркировки.'),
            ('📋','Декларация соответствия','Помощь в получении декларации по техрегламентам ТР ТС 021/2011 и ТР ТС 022/2011.'),
            ('🏷️','ТУ и рецептурный лист','Разработка технических условий и технологической документации.'),
            ('🤝','Сопровождение в производство','После регистрации — прямой старт производства на наших мощностях.'),
        ])}
      </div>
    </div>
  </section>

  <section class="section section--alt" aria-labelledby="steps-title">
    <div class="container">
      <header class="section-header center">
        <h2 class="section-title" id="steps-title">Этапы регистрации бренда напитка</h2>
      </header>
      <div class="steps">
        {steps_html([
            ('Консультация','Анализируем вашу концепцию, помогаем выбрать название и категорию товарного знака.'),
            ('Проверка и поиск','Проверка базы Роспатента на схожие товарные знаки в классах 32 (напитки).'),
            ('Подача заявки','Оформляем и подаём заявку. Средний срок регистрации — 8–18 месяцев.'),
            ('Дизайн упаковки','Параллельно разрабатываем дизайн этикетки и макет упаковки.'),
            ('Декларация соответствия','Получаем декларацию ТР ТС для легального производства и продаж.'),
            ('Старт производства','Передаём документацию в производство — запускаем выпуск вашего напитка.'),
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
            ('Обязательно ли регистрировать торговую марку для выпуска напитка?','Для начала производства регистрация ТМ не обязательна. Однако без неё вы не защищены от копирования. Декларация соответствия обязательна.'),
            ('Сколько времени занимает регистрация ТМ?','Процедура в Роспатенте занимает 8–18 месяцев. Производство можно начать раньше — на основе декларации соответствия.'),
            ('Вы помогаете с разработкой названия и логотипа?','Да. Наши партнёры-дизайнеры разработают название, логотип и полный дизайн этикетки.'),
            ('Что такое декларация соответствия и зачем она нужна?','Декларация подтверждает, что напиток соответствует техрегламентам ТР ТС и безопасен для потребителей. Обязательна для производства и продажи.'),
            ('Можно ли начать продавать до регистрации ТМ?','Да, при наличии декларации соответствия. Но рекомендуем подать заявку на ТМ параллельно с запуском производства.'),
        ])}
      </div>
    </div>
  </section>

  <section class="section section--alt" aria-labelledby="links-title">
    <div class="container">
      <header class="section-header">
        <h2 class="section-title" id="links-title">Связанные услуги</h2>
      </header>
      <nav class="links-hub" aria-label="Связанные услуги">
        {links_hub([
            ('🏭','Контрактный розлив','https://www.ms-bottrade.ru/uslugi/kontraktnyj-rozliv/'),
            ('🧪','Разработка рецептуры','https://www.ms-bottrade.ru/uslugi/razrabotka-receptury/'),
            ('🥫','Розлив в банки','https://www.ms-bottrade.ru/uslugi/rozliv-v-banki/'),
            ('🧴','Розлив в ПЭТ','https://www.ms-bottrade.ru/uslugi/rozliv-v-pet/'),
        ])}
      </nav>
    </div>
  </section>""",
    cta_title='Начать регистрацию бренда напитка',
    cta_text='Оставьте заявку — проконсультируем по всем шагам регистрации и предложим оптимальный план.',
    cta_btn='Получить консультацию',
)

# ══════════════════════════════════════════════
# 6. СЫРЬЁ И КОМПЛЕКТУЮЩИЕ
# ══════════════════════════════════════════════
page(
    filename='syre-i-komplektuyushchie.html',
    title='Сырьё и комплектующие для производства напитков — МС-Трейд',
    desc='Поставляем ингредиенты, ароматизаторы, тару и этикетки для производства напитков. Прямые поставки от проверенных производителей. МС-Трейд.',
    canonical='https://www.ms-bottrade.ru/uslugi/syre-i-komplektuyushchie/',
    og_image='https://www.ms-bottrade.ru/wp-content/uploads/og-ingredients.jpg',
    active_section='uslugi',
    breadcrumb_items=[
        ('Главная','https://www.ms-bottrade.ru/'),
        ('Услуги','https://www.ms-bottrade.ru/uslugi/'),
        ('Сырьё и комплектующие','https://www.ms-bottrade.ru/uslugi/syre-i-komplektuyushchie/'),
    ],
    schema_extra=''',
      {
        "@type": "Service",
        "name": "Продажа сырья и комплектующих для производства напитков",
        "description": "Поставка ингредиентов, ароматизаторов, тары и упаковочных материалов для производства безалкогольных напитков.",
        "provider": {"@id": "https://www.ms-bottrade.ru/#organization"},
        "serviceType": "Продажа сырья для напитков"
      }''',
    hero_badge='Прямые поставки',
    h1='Сырьё и комплектующие для <em>производств�� напитков</em>',
    hero_desc='Поставляем всё необходимое для производства напитков: ароматизаторы, подсластители, тару, этикетки. Прямые контракты с производителями — конкурентные цены.',
    hero_stats=[('Ароматика','РФ и импорт'),('Тара','Банки, ПЭТ, стекло'),('Проверка','Качества'),('Доставка','По России')],
    body_html=f"""
  <section class="section" aria-labelledby="what-title">
    <div class="container">
      <header class="section-header">
        <h2 class="section-title" id="what-title">Что мы поставляем</h2>
        <p class="section-lead">Полный ассортимент ингредиентов и упаковочных материалов для производства напитков.</p>
      </header>
      <div class="cards-grid">
        <div class="card">
          <div class="card__icon" aria-hidden="true">🌺</div>
          <h3 class="card__title">Ароматизаторы и вкусовые добавки</h3>
          <p class="card__text">Российские и импортные ароматизаторы для всех категорий напитков. Натуральные экстракты, идентичные натуральным и искусственные ароматизаторы.</p>
        </div>
        <div class="card">
          <div class="card__icon" aria-hidden="true">🍬</div>
          <h3 class="card__title">Подсластители и сахар</h3>
          <p class="card__text">Сахар, фруктоза, стевия, сукралоза, аспартам, ацесульфам-К. Подбор под требования к составу и вкусовому профилю.</p>
        </div>
        <div class="card">
          <div class="card__icon" aria-hidden="true">💊</div>
          <h3 class="card__title">Функциональные ингредиенты</h3>
          <p class="card__text">Кофеин, таурин, витамины группы B, C, D, электролиты, коллаген, гиалуроновая кислота, адаптогены, BCAA, пробиотики.</p>
        </div>
        <div class="card">
          <div class="card__icon" aria-hidden="true">🥫</div>
          <h3 class="card__title">Тара</h3>
          <p class="card__text">Алюминиевые банки (0,20–0,5 л), ПЭТ-преформы и готовые бутылки (0,5 л, 1,2 л), стеклянные бутылки (0,33 л, 0,5 л), крышки и укупорка.</p>
        </div>
        <div class="card">
          <div class="card__icon" aria-hidden="true">🏷️</div>
          <h3 class="card__title">Этикетки и упаковка</h3>
          <p class="card__text">Самоклеящиеся этикетки, термоусадочные гильзы, картонные короба, поддоны. Производство по вашим макетам.</p>
        </div>
        <div class="card">
          <div class="card__icon" aria-hidden="true">🌊</div>
          <h3 class="card__title">Вода и основы</html>
          <p class="card__text">Очищенная вода, газ (CO₂), кислотообразующие агенты (лимонная, яблочная кислота), консерванты и антиоксиданты.</p>
        </div>
      </div>
    </div>
  </section>

  <section class="section section--alt" aria-labelledby="adv-title">
    <div class="container">
      <header class="section-header center">
        <h2 class="section-title" id="adv-title">Почему выгодно закупать сырьё через МС-Трейд</h2>
      </header>
      <div class="features-list">
        {features_html([
            ('🤝','Прямые договоры с производителями','Работаем без посредников — получаете конкурентные цены на ингредиенты и тару.'),
            ('✅','Контроль качества','Все поставщики проверены. Ингредиенты соответствуют требованиям ТР ТС и HACCP.'),
            ('📦','Совмещение с производством','Закупайте сырьё и сразу размещайте заказ на производство — экономите время и логистику.'),
            ('🚚','Доставка по России','Организуем доставку на ваш склад или сразу на производство МС-Трейд.'),
            ('📋','Полный пакет документов','Сертификаты соответствия, декларации, паспорта качества на все ингредиенты.'),
        ])}
      </div>
    </div>
  </section>

  <section class="section" aria-labelledby="links-title">
    <div class="container">
      <header class="section-header">
        <h2 class="section-title" id="links-title">Связанные услуги</h2>
      </header>
      <nav class="links-hub" aria-label="Связанные услуги">
        {links_hub([
            ('🏭','Контрактный розлив','https://www.ms-bottrade.ru/uslugi/kontraktnyj-rozliv/'),
            ('🧪','Разработка рецептуры','https://www.ms-bottrade.ru/uslugi/razrabotka-receptury/'),
            ('🥫','Розлив в банки','https://www.ms-bottrade.ru/uslugi/rozliv-v-banki/'),
            ('🧴','Розлив в ПЭТ','https://www.ms-bottrade.ru/uslugi/rozliv-v-pet/'),
        ])}
      </nav>
    </div>
  </section>""",
    cta_title='Запросить прайс на сырьё и тару',
    cta_text='Оставьте заявку — пришлём актуальный прайс и проконсультируем по ассортименту.',
    cta_btn='Запросить прайс',
)

print('\nСтраницы услуг созданы!')
