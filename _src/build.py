#!/usr/bin/env python3
"""Сборка внутренних страниц «Северной Волны» из фрагментов pages/*.html"""
import re, pathlib, shutil
R = pathlib.Path(__file__).parent
OUT = R.parent
(OUT / 'assets').mkdir(parents=True, exist_ok=True)
IMG = 'https://nordwave.ru/wp-content/uploads/'

EXTRA_ICONS = '''
<symbol id="i-search" viewBox="0 0 24 24"><g fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/></g></symbol>
<symbol id="i-list" viewBox="0 0 24 24"><g fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M6 3h12a1 1 0 011 1v17l-3-2-2 2-2-2-2 2-2-2-3 2V4a1 1 0 011-1z"/><path d="M9 8h6M9 12h6"/></g></symbol>
<symbol id="i-plus" viewBox="0 0 24 24"><path d="M12 5v14M5 12h14" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/></symbol>
<symbol id="i-copy" viewBox="0 0 24 24"><g fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"><rect x="8" y="8" width="13" height="13" rx="3"/><path d="M16 8V5a2 2 0 00-2-2H5a2 2 0 00-2 2v9a2 2 0 002 2h3"/></g></symbol>
<symbol id="i-flame" viewBox="0 0 24 24"><path d="M12 22c4 0 7-3 7-7 0-5-5-7-4-13-4 2-6 6-6 9-1-1-2-2-2-4-2 2-2 5-2 8 0 4 3 7 7 7z" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round"/></symbol>
<symbol id="i-wind" viewBox="0 0 24 24"><g fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"><path d="M3 8h11a3 3 0 10-3-3M3 12h16a3 3 0 11-3 3M3 16h7"/></g></symbol>
<symbol id="i-shell" viewBox="0 0 24 24"><g fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M12 21C6 21 3 16 3 12a9 9 0 0118 0c0 4-3 9-9 9z"/><path d="M12 21V6M12 21l-6-12M12 21l6-12M12 21L3.5 13M12 21l8.5-8"/></g></symbol>
<symbol id="i-caviar" viewBox="0 0 24 24"><g fill="none" stroke="currentColor" stroke-width="1.6"><circle cx="8" cy="9" r="3"/><circle cx="15.5" cy="8" r="3"/><circle cx="12" cy="15" r="3"/><circle cx="18" cy="15.5" r="2.5"/><circle cx="6" cy="16" r="2.5"/></g></symbol>
<symbol id="i-info" viewBox="0 0 24 24"><g fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><circle cx="12" cy="12" r="9"/><path d="M12 11v6M12 7.5v.5"/></g></symbol>
<symbol id="i-shield" viewBox="0 0 24 24"><g fill="none" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round"><path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M8.5 12l2.5 2.5 4.5-5" stroke-linecap="round"/></g></symbol>
<symbol id="i-factory" viewBox="0 0 24 24"><g fill="none" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round"><path d="M3 21V10l6 4v-4l6 4V4h5v17z"/><path d="M7 17h2M12 17h2M17 17h1"/></g></symbol>
<symbol id="i-users" viewBox="0 0 24 24"><g fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"><circle cx="9" cy="8" r="3.5"/><path d="M2.5 20c.5-3.5 3.2-5.5 6.5-5.5s6 2 6.5 5.5"/><path d="M16 4.5a3.5 3.5 0 010 7M18 14.5c2 .6 3.3 2.5 3.5 5.5"/></g></symbol>
<symbol id="i-ruble" viewBox="0 0 24 24"><g fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><path d="M8 21V3h6a4.5 4.5 0 010 9H6M6 16h9"/></g></symbol>
<symbol id="i-star" viewBox="0 0 24 24"><path d="M12 3l2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1-4.4-4.3 6.1-.9z" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round"/></symbol>
<symbol id="i-share" viewBox="0 0 24 24"><g fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><circle cx="18" cy="5" r="2.5"/><circle cx="6" cy="12" r="2.5"/><circle cx="18" cy="19" r="2.5"/><path d="M8.2 10.8l7.6-4.4M8.2 13.2l7.6 4.4"/></g></symbol>
<symbol id="i-eye" viewBox="0 0 24 24"><g fill="none" stroke="currentColor" stroke-width="1.7"><path d="M2 12s3.5-7 10-7 10 7 10 7-3.5 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/></g></symbol>
<symbol id="i-scale" viewBox="0 0 24 24"><g fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3v18M5 21h14M4 7h16M7 7l-3 7a3 3 0 006 0zM17 7l-3 7a3 3 0 006 0z"/></g></symbol>
'''
sprite = (R / 'sprite.svg').read_text().replace('</defs>', EXTRA_ICONS + '</defs>')
sprite = re.sub(r'\s*\n\s*', '\n', sprite).strip()
(OUT / 'assets' / 'icons.js').write_text(
    '/* Иконки и логотип: вставляются в начало <body>, чтобы <use href="#..."> работал и при открытии файла с диска */\n'
    'document.body.insertAdjacentHTML("afterbegin",' + repr(sprite).replace("\\n", "") + ');\n')
(OUT / 'assets' / 'nw.css').write_text('/* Северная Волна — стили сайта. База = утверждённая главная */\n'
    + (R / 'base.css').read_text() + (R / 'extra.css').read_text() + (R / 'dd.css').read_text() + (R / 'deco.css').read_text() + (R / 'v2.css').read_text() + (R / 'mm.css').read_text())
(OUT / 'assets' / 'nw.js').write_text((R / 'nw.js').read_text() + (R / 'dd.js').read_text() + (R / 'deco.js').read_text())
shutil.copy(R / 'data.js', OUT / 'assets' / 'catalog-data.js')

MENU = [('catalog', 'catalog.html', 'Каталог'), ('services', 'services.html', 'Услуги'),
        ('terms', 'delivery.html', 'Условия работы'), ('about', 'about.html', 'О компании'),
        ('blog', 'blog.html', 'Статьи'), ('contacts', 'contacts.html', 'Контакты')]

def head(title, desc):
    return f'''<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:site_name" content="Северная Волна">
<meta name="theme-color" content="#0b7ac6">
<link rel="icon" href="favicon.ico" sizes="any">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="manifest" href="site.webmanifest">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700;800&family=Playfair+Display:ital,wght@0,500;0,600;0,700;1,500;1,600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/nw.css">
<link rel="stylesheet" href="assets/site.css">
<script defer src="assets/forms.js"></script>
</head>
<body>
<script src="assets/icons.js"></script>
'''

DD_CATS = [('chilled','i-fish','Филе охлаждённое','Форель, лосось',4),('frozen','i-snow','Филе замороженное','Треска, судак, палтус',18),
 ('whole','i-fish','Рыба охл. и с/м','Тушки, потрошёная',15),('salted','i-leaf','Рыба слабосолёная','Ручной посол',10),
 ('cold','i-wind','Холодного копчения','Натуральный дым',17),('hot','i-flame','Горячего копчения','Своя коптильня',17),
 ('herring','i-box','Пресервы из сельди','В заливках',6),('sea','i-shell','Морепродукты','Креветки, мидии, гребешок',25),
 ('caviar','i-caviar','Икра','Лососевая с/с',2),('kelp','i-leaf','Морская капуста','Салат овощной',1),
 ('asia','i-chef','Паназиатская кухня','Соусы, рис и лапша',51)]

def dropdown(on):
    items = '\n'.join(f'          <a class="dd-i" href="catalog.html#{c}"><span class="ic"><svg><use href="#{ic}"/></svg></span><span><b>{n}</b><small>{d}</small></span><em>{k}</em></a>' for c, ic, n, d, k in DD_CATS)
    return f'''      <div class="dd" id="dd">
        <a href="catalog.html" class="dd-t{" on" if on else ""}"{" aria-current=\"page\"" if on else ""}>Каталог</a><button class="dd-x" type="button" aria-label="Открыть категории каталога" aria-expanded="false" aria-controls="dd-p"><svg viewBox="0 0 24 24"><path d="M6 9l6 6 6-6" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg></button>
        <div class="dd-p" id="dd-p"><div class="wrap dd-in">
          <div class="dd-grid">
{items}
          </div>
          <div class="dd-side">
            <a class="dd-promo" href="catalog.html"><span class="dd-k">166 позиций</span><b>Весь каталог</b><span>Цены за кг, поиск и фильтры. Собирайте список и отправляйте одной заявкой.</span><i>Открыть каталог <svg><use href="#i-ar"/></svg></i><svg class="bear" viewBox="0 0 69 55" aria-hidden="true"><use href="#bear"/></svg></a>
            <a class="dd-mini" href="services.html"><svg><use href="#i-knife"/></svg><span><b>Нарезка под техкарты</b><small>Сделаем продукт по вашему ТЗ</small></span></a>
          </div>
        </div></div>
      </div>'''

def header(active):
    menu = dropdown(active == 'catalog') + '\n' + '\n'.join(f'      <a href="{h}"{" class=\"on\" aria-current=\"page\"" if k == active else ""}>{t}</a>' for k, h, t in MENU if k != 'catalog')
    return f'''<div class="topbar">
  <div class="wrap">
    <span><i class="dot"></i>Режим работы: <b>Пн–Пт, 07:00–18:00</b></span>
    <span>Санкт-Петербург и Ленинградская область · <a href="mailto:zkz@nordwave.ru"><b>zkz@nordwave.ru</b></a></span>
  </div>
</div>
<header class="hdr" id="hdr">
  <div class="wrap">
    <a href="index.html" class="logo" aria-label="Северная Волна — на главную">
      <svg class="bear" viewBox="0 0 69 55"><use href="#bear"/></svg>
      <span class="logo-t">Северная Волна<small>Производственная компания</small></span>
    </a>
    <nav class="menu" id="menu">
{menu}
      <div class="mm-extra">
        <a class="btn btn-wine" href="contacts.html#form" data-modal>Оставить заявку</a>
        <div class="mm-ct">
          <a href="tel:+79111489999"><span class="ic"><svg><use href="#i-phone"/></svg></span><span><small>Отдел продаж</small><b>+7 (911) 148-99-99</b></span></a>
          <a href="mailto:zkz@nordwave.ru"><span class="ic"><svg><use href="#i-mail"/></svg></span><span><small>Почта</small><b>zkz@nordwave.ru</b></span></a>
          <div><span class="ic"><svg><use href="#i-clock"/></svg></span><span><small>Режим работы</small><b>Пн–Пт, 07:00–18:00</b></span></div>
          <a href="contacts.html"><span class="ic"><svg><use href="#i-pin"/></svg></span><span><small>Производство</small><b>пгт им. Свердлова</b></span></a>
        </div>
        <div class="mm-soc">
          <a href="https://wa.me/79111489999" target="_blank" rel="noopener"><svg viewBox="0 0 24 24"><path d="M4 20l1.3-3.9A8.5 8.5 0 1112 20.5a8.4 8.4 0 01-4.1-1z" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/><path d="M9 8.5c0 3.5 3 6.5 6.5 6.5l1-1.6-2-1-1 .9c-1-.4-2.4-1.8-2.8-2.8l.9-1-1-2z" fill="currentColor"/></svg>WhatsApp</a>
          <a href="https://t.me/+79111489999" target="_blank" rel="noopener"><svg viewBox="0 0 24 24"><path d="M21 4L3 11l6 2 2 6 3-4 5 4z" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/><path d="M9 13l12-9" stroke="currentColor" stroke-width="1.8"/></svg>Telegram</a>
        </div>
      </div>
    </nav>
    <div class="hdr-cta">
      <a class="tel" href="tel:+79111489999">+7 (911) 148-99-99<small>Отдел продаж</small></a>
      <button class="req-btn" id="req-btn" aria-label="Список заявки"><svg><use href="#i-list"/></svg><b>0</b></button>
      <a class="btn btn-wine" href="contacts.html#form" data-modal>Оставить заявку</a>
      <button class="burger" id="burger" aria-label="Меню"><i></i><i></i><i></i></button>
    </div>
  </div>
</header>
'''

def waves():
    p = '<path d="M0 50C240 10 480 10 720 50S1200 90 1440 50S1920 10 2160 50S2640 90 2880 50V100H0Z"/>'
    return ('<div class="hero-waves" aria-hidden="true">' + ''.join(
        f'<svg class="wv {w}" viewBox="0 0 2880 100" preserveAspectRatio="none">{p}</svg>' for w in ('w1', 'w2', 'w3')) + '</div>')

FOOTER = '''<footer>
  <svg class="wave" viewBox="0 0 1440 60" preserveAspectRatio="none" aria-hidden="true"><path d="M0 30c120-26 240-26 360 0s240 26 360 0 240-26 360 0 240 26 360 0v30H0z" fill="#06467a"/></svg>
  <div class="wrap">
    <div class="f-top">
      <div>
        <a href="index.html" class="logo"><svg class="bear" viewBox="0 0 69 55" style="color:#fff"><use href="#bear"/></svg><span class="logo-t">Северная Волна<small>Производственная компания</small></span></a>
        <p>Производство и поставка свежей рыбы и морепродуктов для бизнеса Санкт-Петербурга с 2008 года.</p>
      </div>
      <div><h4>Каталог</h4><ul><li><a href="catalog.html#chilled">Рыба и филе</a></li><li><a href="catalog.html#caviar">Икра</a></li><li><a href="catalog.html#sea">Морепродукты</a></li><li><a href="catalog.html#kelp">Морская капуста</a></li><li><a href="catalog.html#asia">Паназиатская кухня</a></li></ul></div>
      <div><h4>Клиентам</h4><ul><li><a href="delivery.html">Условия работы</a></li><li><a href="delivery.html#pay">Оплата и документы</a></li><li><a href="services.html#processing">Переработка сырья</a></li><li><a href="services.html#tz">Продукция по ТЗ</a></li></ul></div>
      <div><h4>Компания</h4><ul><li><a href="about.html">О компании</a></li><li><a href="blog.html">Статьи</a></li><li><a href="contacts.html">Контакты</a></li><li><a href="privacy.html">Политика обработки персональных данных</a></li></ul></div>
      <div><h4>Реквизиты</h4><ul><li>ООО «ПК «Северная Волна»</li><li>ИНН 4703154611</li><li>КПП 470301001</li><li>ОГРН 1184704002878</li></ul></div>
    </div>
    <div class="f-bot"><span>© 2008–2026 ООО «ПК «Северная Волна»</span><a href="privacy.html">Политика обработки персональных данных</a></div>
  </div>
</footer>
'''

OVERLAYS = '''<div class="progress" id="progress"></div>
<button class="totop" id="totop" aria-label="Наверх"><svg><use href="#i-ar"/></svg></button>

<div class="modal" id="modal" aria-hidden="true">
  <div class="m-ov" data-close></div>
  <div class="m-box" role="dialog" aria-modal="true" aria-labelledby="m-title">
    <button class="m-x" data-close aria-label="Закрыть"></button>
    <div class="m-side">
      <svg class="big bear" viewBox="0 0 69 55" aria-hidden="true"><use href="#bear"/></svg>
      <div>
        <svg class="bear" viewBox="0 0 69 55"><use href="#bear"/></svg>
        <h3>Северная Волна</h3>
        <p>Свежая рыба и морепродукты для ресторанов, отелей и магазинов Петербурга с 2008 года.</p>
      </div>
      <ul>
        <li><svg><use href="#i-check"/></svg>Ответим в рабочее время</li>
        <li><svg><use href="#i-check"/></svg>Подберём ассортимент под меню</li>
        <li><svg><use href="#i-check"/></svg>Бесплатная доставка от 10 000 ₽</li>
      </ul>
      <a href="tel:+79111489999">+7 (911) 148-99-99</a>
    </div>
    <div class="m-main" id="m-main">
      <h3 id="m-title">Оставить заявку</h3>
      <p>Подготовьте письмо и отправьте его из своей почты.</p>
      <form id="m-form" method="dialog">
        <div class="fi"><label>Что вас интересует</label>
          <div class="chips">
            <label><input type="radio" name="mtopic" value="Заказ" checked><span>Заказ</span></label>
            <label><input type="radio" name="mtopic" value="Консультация"><span>Консультация</span></label>
            <label><input type="radio" name="mtopic" value="Переработка"><span>Переработка / ТЗ</span></label>
            <label><input type="radio" name="mtopic" value="Сотрудничество"><span>Сотрудничество</span></label>
          </div>
        </div>
        <div class="r2">
          <div class="fi"><label for="m1">Имя</label><input id="m1" name="name" placeholder="Как к вам обращаться" required></div>
          <div class="fi"><label for="m2">Телефон</label><input id="m2" name="phone" type="tel" placeholder="+7 (___) ___-__-__" required></div>
        </div>
        <div class="r2">
          <div class="fi"><label for="m5">E-mail</label><input id="m5" name="email" type="email" placeholder="name@company.ru" required autocomplete="email"></div>
          <div class="fi"><label for="m3">Компания</label><input id="m3" name="company" placeholder="Ресторан, магазин, сеть…"></div>
        </div>
        <div class="fi"><label for="m4">Комментарий</label><textarea id="m4" name="msg" placeholder="Позиции, объёмы, периодичность"></textarea></div>
        <label class="cons"><input type="checkbox" required name="consent"><span>Я даю <a href="consent.html" target="_blank" rel="noopener">согласие на обработку персональных данных</a> для ответа на заявку.</span></label>
        <p class="cons"><a href="privacy.html" target="_blank" rel="noopener">Политика обработки персональных данных</a></p>
        <button class="btn btn-wine" type="submit">Подготовить письмо <svg><use href="#i-ar"/></svg></button>
        <div class="mail-preview" hidden aria-live="polite">Отправьте письмо на <b>zkz@nordwave.ru</b> из своей почты. Текст можно скопировать.
          <textarea readonly aria-label="Текст письма"></textarea><a>Открыть почтовое приложение</a>
        </div>
      </form>
    </div>
  </div>
</div>

<div class="drw" id="drw" aria-label="Список заявки">
  <div class="ov" data-dclose></div>
  <aside class="pn" role="dialog" aria-modal="true">
    <div class="drw-h"><h3>Список заявки</h3><button class="m-x" data-dclose aria-label="Закрыть"></button></div>
    <div class="drw-b" id="drw-b"></div>
    <div class="drw-f" id="drw-f">
      <div class="tot"><span>Ориентировочно</span><b id="drw-sum">0 ₽</b></div>
      <p class="hint">Это не оплата: менеджер проверит наличие, фасовку и пришлёт счёт.</p>
      <form id="drw-form" method="dialog">
        <div class="r2">
          <div class="fi"><input name="name" placeholder="Имя" required aria-label="Имя"></div>
          <div class="fi"><input name="phone" type="tel" placeholder="Телефон" required aria-label="Телефон"></div>
        </div>
        <div class="r2">
          <div class="fi"><input name="email" type="email" placeholder="E-mail" required aria-label="E-mail" autocomplete="email"></div>
          <div class="fi"><input name="company" placeholder="Компания / ИНН" aria-label="Компания"></div>
        </div>
        <label class="cons"><input type="checkbox" required name="consent"><span>Я даю <a href="consent.html" target="_blank" rel="noopener">согласие на обработку персональных данных</a> для ответа на заявку.</span></label>
        <p class="cons"><a href="privacy.html" target="_blank" rel="noopener">Политика обработки персональных данных</a></p>
        <button class="btn btn-wine" type="submit">Подготовить письмо <svg><use href="#i-ar"/></svg></button>
        <div class="mail-preview" hidden aria-live="polite">Отправьте письмо на <b>zkz@nordwave.ru</b> из своей почты. Текст можно скопировать.
          <textarea readonly aria-label="Текст письма"></textarea><a>Открыть почтовое приложение</a>
        </div>
      </form>
    </div>
  </aside>
</div>
'''

def build(src):
    t = src.read_text()
    meta = dict(re.findall(r'<!--(\w+):\s*(.*?)-->', t.split('\n\n', 1)[0]))
    body, _, script = t.split('\n\n', 1)[1].partition('<!--script-->')
    body = body.replace('{IMG}', IMG).replace('{WAVES}', waves())
    html = (head(meta['title'], meta['desc']) + (header(meta.get('active', '')) if meta.get('bare') != '1' else '')
            + '<main>\n' + body.strip() + '\n</main>\n' + FOOTER + OVERLAYS
            + '<script src="assets/catalog-data.js?v=20261221"></script>\n<script src="assets/nw.js?v=20261221"></script>\n'
            + (f'<script>\n{script.strip()}\n</script>\n' if script.strip() else '') + '</body>\n</html>\n')
    (OUT / src.name).write_text(html)
    print(f'{src.name:18} {len(html)//1024} KB')

for f in sorted((R / 'pages').glob('*.html')):
    build(f)
