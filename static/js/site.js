(function () {
  'use strict';

  var nav = document.getElementById('nav');
  var burger = document.querySelector('.burger');
  var megaBtns = Array.prototype.slice.call(document.querySelectorAll('.nav-btn[data-mega]'));

  function cerrarMegas(excepto) {
    megaBtns.forEach(function (b) {
      if (b === excepto) return;
      b.setAttribute('aria-expanded', 'false');
      var m = document.getElementById(b.dataset.mega);
      if (m) m.removeAttribute('data-open');
    });
  }

  megaBtns.forEach(function (btn) {
    var mega = document.getElementById(btn.dataset.mega);
    if (!mega) return;
    btn.addEventListener('click', function (e) {
      e.stopPropagation();
      var abierto = btn.getAttribute('aria-expanded') === 'true';
      cerrarMegas(btn);
      btn.setAttribute('aria-expanded', abierto ? 'false' : 'true');
      if (abierto) mega.removeAttribute('data-open');
      else mega.setAttribute('data-open', '');
    });
  });

  // en escritorio, abrir al pasar el ratón
  var finePointer = window.matchMedia('(hover:hover) and (min-width:981px)');
  megaBtns.forEach(function (btn) {
    var mega = document.getElementById(btn.dataset.mega);
    if (!mega) return;
    var item = btn.parentNode, t;
    item.addEventListener('mouseenter', function () {
      if (!finePointer.matches) return;
      clearTimeout(t);
      cerrarMegas(btn);
      btn.setAttribute('aria-expanded', 'true');
      mega.setAttribute('data-open', '');
    });
    item.addEventListener('mouseleave', function () {
      if (!finePointer.matches) return;
      t = setTimeout(function () {
        btn.setAttribute('aria-expanded', 'false');
        mega.removeAttribute('data-open');
      }, 140);
    });
  });

  document.addEventListener('click', function (e) {
    if (!e.target.closest('.nav-item')) cerrarMegas(null);
  });
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape') {
      cerrarMegas(null);
      if (burger && burger.getAttribute('aria-expanded') === 'true') burger.click();
    }
  });

  if (burger && nav) {
    burger.addEventListener('click', function () {
      var abierto = burger.getAttribute('aria-expanded') === 'true';
      burger.setAttribute('aria-expanded', abierto ? 'false' : 'true');
      burger.setAttribute('aria-label', abierto ? 'Abrir menú' : 'Cerrar menú');
      if (abierto) { nav.removeAttribute('data-open'); document.body.style.overflow = ''; }
      else { nav.setAttribute('data-open', ''); document.body.style.overflow = 'hidden'; }
      cerrarMegas(null);
    });
  }

  // enlaces ancla al formulario: enfocar el primer campo
  document.addEventListener('click', function (e) {
    var a = e.target.closest('a[href="#presupuesto"]');
    if (!a) return;
    var f = document.getElementById('presupuesto');
    if (!f) return;
    setTimeout(function () {
      var campo = f.querySelector('select,input[type="text"]');
      if (campo) campo.focus({ preventScroll: true });
    }, 420);
  });

  // validación ligera: mensajes en español y marcar el primer campo con error
  var form = document.getElementById('presupuesto');
  if (form) {
    form.addEventListener('submit', function (e) {
      var malo = form.querySelector(':invalid');
      if (malo) {
        e.preventDefault();
        malo.focus();
        malo.scrollIntoView({ block: 'center', behavior: 'smooth' });
      }
    });
    form.querySelectorAll('input,select,textarea').forEach(function (c) {
      c.addEventListener('invalid', function () {
        if (c.validity.valueMissing) c.setCustomValidity('Este campo hace falta para poder llamarte.');
        else if (c.validity.typeMismatch && c.type === 'email') c.setCustomValidity('Revisa el correo, parece que falta algo.');
        else c.setCustomValidity('');
      });
      c.addEventListener('input', function () { c.setCustomValidity(''); });
    });
  }
})();
