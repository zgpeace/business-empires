/* A figure's anchor belongs to the story. Closing the lightbox restores keyboard focus. */
(() => {
  const view = document.querySelector('#viewer');
  if (typeof view.showModal !== 'function') return;
  const figures = Array.from(document.querySelectorAll('.story figure'));
  const image = view.querySelector('img');
  const frame = view.querySelector('.frame');
  const zoom = view.querySelector('.zoom');
  const back = view.querySelector('.return');
  let current = 0;
  function enlarge(on) {
    frame.classList.toggle('enlarged', on);
    zoom.textContent = on ? '适合屏幕' : '放大';
    zoom.setAttribute('aria-pressed',String(on));
    frame.scrollTo(0,0);
  }
  function show(index) {
    current = (index+figures.length)%figures.length;
    const figure = figures[current];
    const source = figure.querySelector('img');
    image.alt = source.alt;
    image.src = source.src;
    view.querySelector('output').textContent = (current + 1) + ' / ' + figures.length;
    view.querySelector('.caption').textContent = figure.querySelector('figcaption').textContent;
    back.href = '#' + figure.id;
    enlarge(false);
    if (!view.open) view.showModal();
  }
  figures.forEach((figure,i) => {
    const target = figure.querySelector('.art');
    target.addEventListener('click', ev => {
      if (ev.ctrlKey || ev.metaKey || ev.shiftKey || ev.altKey) return;
      ev.preventDefault();show(i);
    });
  });
  view.querySelector('.close').onclick = () => view.close();
  back.onclick = () => view.close();
  view.querySelector('.prev').onclick = () => show(current-1);
  view.querySelector('.next').onclick = () => show(current+1);
  zoom.onclick = image.onclick = () => enlarge(!frame.classList.contains('enlarged'));
  view.addEventListener('keydown',ev => {
    if (ev.key==='ArrowLeft' || ev.key==='ArrowRight') {
      ev.preventDefault();
      show(current+(ev.key==='ArrowRight' ? 1 : -1));
    }
  });
})();
