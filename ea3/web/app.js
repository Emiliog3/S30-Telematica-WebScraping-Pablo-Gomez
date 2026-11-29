/* Lectura: tomamos el modelo que Python dejó integrado dentro del HTML.
   Finalidad: este módulo puede trabajar sin llamadas externas y también sin conexión. */
const datos = window.EA3_DATOS;

/* Lectura: declaramos el formateador de pesos colombianos una sola vez.
   Finalidad: evitamos repetir reglas de presentación y mantenemos las cifras legibles. */
const pesos = new Intl.NumberFormat('es-CO', { maximumFractionDigits: 0 });

/* Lectura: buscamos una etiqueta por su identificador único en el HTML.
   Finalidad: el resto del programa puede actualizar la pantalla con claridad. */
const elemento = (id) => document.getElementById(id);

/* Lectura: convertimos un nombre de método en un identificador seguro para una clase.
   Finalidad: separamos estilo visual de los datos sin insertar HTML arbitrario. */
function claseMetodo(nombre) {
  return nombre.toLowerCase().replace(/[^a-z0-9]/g, '-');
}

/* Lectura: esta función dibuja las barras usando elementos del documento.
   Finalidad: la gráfica muestra únicamente los resultados que figuran en el CSV histórico. */
function dibujarGrafico(metrica) {
  const contenedor = elemento('grafico');
  const esCompletitud = metrica === 'completitud';
  const maximo = esCompletitud ? 100 : Math.max(...datos.metricas.map((fila) => fila.segundos));

  // Lectura: retiramos los elementos anteriores antes de cambiar de indicador.
  // Finalidad: no duplicamos las barras al pulsar varias veces los controles.
  contenedor.replaceChildren();

  // Lectura: recorremos cada uno de los tres métodos medidos en la EA1.
  // Finalidad: el sitio mantiene exactamente las mismas observaciones originales.
  datos.metricas.forEach((fila) => {
    const valor = esCompletitud ? fila.completitud_pct : fila.segundos;
    const porcentaje = maximo > 0 ? (valor / maximo) * 100 : 0;
    const filaVisual = document.createElement('div');
    filaVisual.className = 'grafico__fila';

    const etiqueta = document.createElement('strong');
    etiqueta.className = 'grafico__nombre';
    etiqueta.textContent = fila.metodo;

    const pista = document.createElement('div');
    pista.className = 'grafico__pista';
    pista.setAttribute('role', 'img');
    pista.setAttribute('aria-label', `${fila.metodo}: ${esCompletitud ? valor.toLocaleString('es-CO') + ' por ciento' : valor.toLocaleString('es-CO') + ' segundos'}`);

    const barra = document.createElement('div');
    barra.className = `grafico__barra grafico__barra--${claseMetodo(fila.metodo)}`;
    barra.style.width = `${porcentaje}%`;
    pista.appendChild(barra);

    const cifra = document.createElement('span');
    cifra.className = 'grafico__valor';
    cifra.textContent = esCompletitud ? `${valor.toLocaleString('es-CO')} %` : `${valor.toLocaleString('es-CO')} s`;
    filaVisual.append(etiqueta, pista, cifra);
    contenedor.appendChild(filaVisual);
  });

  // Lectura: cambiamos título, explicación y estado accesible de los dos botones.
  // Finalidad: toda persona puede identificar el indicador que se está representando.
  elemento('titulo-metrica').textContent = esCompletitud ? 'Porcentaje de campos recuperados' : 'Tiempo de ejecución medido (segundos)';
  elemento('lectura-grafico').textContent = esCompletitud
    ? 'BeautifulSoup y Selenium alcanzaron el 100 % en el respaldo; Scrapy registró el 87,5 %. Se trata de una sola ejecución académica.'
    : 'Estos tiempos corresponden únicamente al entorno utilizado el 26 de octubre de 2026; no permiten afirmar cuál biblioteca es siempre más rápida.';

  [['boton-completitud', esCompletitud], ['boton-tiempo', !esCompletitud]].forEach(([id, activo]) => {
    elemento(id).classList.toggle('activo', activo);
    elemento(id).setAttribute('aria-pressed', String(activo));
  });
}

/* Lectura: leemos la posición de la barra deslizante y calculamos un descuento.
   Finalidad: el cálculo es únicamente ilustrativo y no modifica el precio histórico. */
function actualizarSimulacion() {
  const porcentaje = Number(elemento('descuento').value);
  const base = datos.producto.precio_cop;
  const precioSimulado = Math.round(base * (1 - porcentaje / 100));
  const ahorro = base - precioSimulado;

  // Lectura: mostramos porcentajes, totales y ahorros con la misma regla numérica.
  // Finalidad: el resultado responde al movimiento del control en tiempo real.
  elemento('descuento-etiqueta').textContent = `${porcentaje} %`;
  elemento('resultado-simulacion').textContent = `$ ${pesos.format(precioSimulado)} COP`;
  elemento('ahorro-simulacion').textContent = `Ahorro simulado: $ ${pesos.format(ahorro)} COP`;
}

/* Lectura: registramos los tres controles cuando el archivo termina de cargarse.
   Finalidad: cada interacción funciona en el archivo local y en GitHub Pages. */
if (datos && Array.isArray(datos.metricas) && datos.producto) {
  elemento('boton-completitud').addEventListener('click', () => dibujarGrafico('completitud'));
  elemento('boton-tiempo').addEventListener('click', () => dibujarGrafico('tiempo'));
  elemento('descuento').addEventListener('input', actualizarSimulacion);
  dibujarGrafico('completitud');
  actualizarSimulacion();
}
