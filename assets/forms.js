/* Сайт размещён на GitHub Pages. Письмо отправляет сам пользователь. */
(() => {
  const address = 'zkz@nordwave.ru';
  const names = {name:'Имя', phone:'Телефон', email:'Почта', company:'Компания / ИНН', msg:'Комментарий'};
  for (const form of document.querySelectorAll('#lead,#m-form,#drw-form')) {
    const preview = form.querySelector('.mail-preview');
    const body = preview.querySelector('textarea');
    form.addEventListener('input', () => { preview.hidden = true });
    form.addEventListener('submit', event => {
      event.preventDefault();
      const fields = new FormData(form);
      const topic = fields.get('topic') || fields.get('mtopic') || 'Заказ';
      const lines = [topic, ''];
      for (const [key,label] of Object.entries(names)) {
        const value = fields.get(key)?.trim();
        if (value) lines.push(label + ': ' + value);
      }
      if (form.id === 'drw-form') {
        lines.push('');
        for (const row of document.querySelectorAll('#drw-b .ri')) {
          const item = NW_PRODUCTS.find(p => p.id === row.dataset.id);
          const amount = row.querySelector('input').value;
          lines.push(item.n + ' — ' + amount + ' ' + NW.unitOf(item) + ' (' + item.p + ' ₽ / ' + item.u + ')');
        }
        lines.push('Ориентировочная сумма ' + document.querySelector('#drw-sum').textContent);
      }
      lines.push('', 'Даю согласие на обработку персональных данных по условиям от 21.12.2026.');
      body.value = lines.join('\n');
      preview.hidden = false;
      const link = preview.querySelector('a');
      const uri = 'mailto:' + address + '?subject=' + encodeURIComponent(topic) + '&body=' + encodeURIComponent(body.value);
      link.hidden = uri.length > 1900;
      if (!link.hidden) link.href = uri;
      body.focus({preventScroll:true});
      body.select();
      preview.scrollIntoView({block:'nearest'});
    });
  }
})();
