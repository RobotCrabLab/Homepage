/* Breadboard Bay's only script: the photo viewer on the Photography page.
   Without it, a photo's link just opens the photo. */
(function () {
  'use strict';
  const viewer = document.querySelector('.viewer');
  if (!viewer || !viewer.showModal) return;
  const img = viewer.querySelector('.viewer-img');
  const caption = viewer.querySelector('.viewer-caption');

  document.querySelectorAll('.shot-link').forEach(function (link) {
    link.addEventListener('click', function (e) {
      if (e.metaKey || e.ctrlKey || e.shiftKey) return;   // let a new tab or window open as usual
      e.preventDefault();
      const print = link.querySelector('img');
      // Show the small copy that's already on the page straight away, then swap in the
      // large one once it has arrived
      const large = new Image();
      large.onload = function () { if (img.dataset.want === link.href) img.src = link.href; };
      img.dataset.want = link.href;
      img.style.setProperty('--w', print.getAttribute('width') + 'px');   // the large copy's size and shape,
      img.style.setProperty('--r', print.getAttribute('width') + ' / ' + print.getAttribute('height'));   // so the swap doesn't change the frame
      img.src = print.currentSrc || print.src;
      img.alt = print.alt;
      large.src = link.href;
      caption.textContent = link.dataset.title + (link.dataset.note ? ', ' + link.dataset.note.toLowerCase() : '');
      viewer.showModal();
    });
  });
  viewer.addEventListener('click', function (e) { if (e.target === viewer) viewer.close(); });
  viewer.addEventListener('close', function () { img.dataset.want = ''; img.removeAttribute('src'); });
})();
