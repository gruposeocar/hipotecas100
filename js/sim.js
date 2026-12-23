/* Simulador de hipoteca al 100%. Sin dependencias, sin enviar ningún dato. */
(function () {
  'use strict';
  var sim = document.getElementById('sim');
  if (!sim) return;

  var eur = new Intl.NumberFormat('es-ES', {
    style: 'currency', currency: 'EUR', maximumFractionDigits: 0
  });
  var eur2 = new Intl.NumberFormat('es-ES', {
    style: 'currency', currency: 'EUR', maximumFractionDigits: 0
  });

  function $(id) { return document.getElementById(id); }
  function num(id, def) {
    var v = parseFloat(String($(id).value).replace(',', '.'));
    return isFinite(v) && v >= 0 ? v : def;
  }

  /* Cuota del sistema francés */
  function cuota(capital, tinAnual, anios) {
    var n = anios * 12;
    var i = tinAnual / 100 / 12;
    if (n <= 0) return 0;
    if (i === 0) return capital / n;
    return capital * i / (1 - Math.pow(1 + i, -n));
  }

  function calcular() {
    var precio = num('s-precio', 0);
    var pctGastos = num('s-tipovi', 10);
    var pctAval = num('s-aval', 20);
    var tin = num('s-tin', 2.96);
    var anios = Math.max(1, Math.min(40, num('s-plazo', 30)));
    var ingresos = num('s-ingresos', 0);
    var deudas = num('s-deudas', 0);

    /* Con aval el banco llega al 100% del precio; sin aval, al 80%. */
    var pctFinanciado = pctAval > 0 ? 100 : 80;
    var presta = precio * pctFinanciado / 100;
    var entrada = precio - presta;
    var gastos = precio * pctGastos / 100;
    var ahorro = entrada + gastos;
    var avalado = presta * pctAval / 100;

    var c = cuota(presta, tin, anios);
    var intereses = c * anios * 12 - presta;

    $('s-ahorro').textContent = eur.format(ahorro);
    $('s-presta').textContent = eur.format(presta) + ' (' + pctFinanciado + '%)';
    $('s-avalado').textContent = pctAval > 0
      ? eur.format(avalado) + ' (' + pctAval + '% del préstamo)'
      : 'Sin aval';
    $('s-entrada').textContent = eur.format(entrada);
    $('s-gastos').textContent = eur.format(gastos) + ' (' + pctGastos + '%)';
    $('s-cuota').textContent = eur2.format(c) + ' al mes';
    $('s-intereses').textContent = eur.format(Math.max(0, intereses));

    /* Ratio de endeudamiento */
    var box = $('s-ratiobox'), txt = $('s-ratiotxt');
    box.classList.remove('ok', 'warn', 'bad');
    if (ingresos <= 0) {
      txt.textContent = 'Pon tus ingresos netos para ver si el ratio cuadra.';
      return;
    }
    var ratio = (c + deudas) / ingresos * 100;
    var r = ratio.toFixed(1).replace('.', ',');
    if (ratio <= 30) {
      box.classList.add('ok');
      txt.textContent = 'Ratio de endeudamiento del ' + r + '%. Cómodo: por debajo del 30%.';
    } else if (ratio <= 35) {
      box.classList.add('warn');
      txt.textContent = 'Ratio del ' + r + '%. Ajustado pero viable: el tope habitual es el 35%.';
    } else {
      box.classList.add('bad');
      txt.textContent = 'Ratio del ' + r + '%. Por encima del 35% que admite la banca. '
        + 'Prueba a alargar el plazo, sumar un segundo titular o bajar el precio.';
    }
  }

  sim.addEventListener('input', calcular);
  sim.addEventListener('change', calcular);
  calcular();
})();
