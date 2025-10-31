# Testing - Juego de Truco

Se han implementado tests unitarios para el juego de Truco, cubriendo todos los componentes principales del sistema. La suite de pruebas está organizada en módulos independientes que verifican el comportamiento de cada clase fundamental del juego.

## Estructura de Tests Implementados

1. Tests de Cartas (`tests/test_carta.py`)

Objetivo: Verificar el comportamiento correcto de las cartas individuales.

- Test de valor de envido
  - Verifica que las cartas del 1 al 7 retornen su valor nominal.
  - Confirma que las cartas 10, 11 y 12 retornen valor 0 para envido.
  - Asegura el cálculo correcto para todas las combinaciones válidas.

- Test de cartas buenas para truco
  - Valida la identificación correcta de cartas fuertes:
    - 1 de espadas y 1 de basto
    - 7 de espadas y 7 de oro
    - 2 y 3 de cualquier palo
  - Verifica que otras cartas no sean consideradas buenas.

- Test de representación
  - Asegura que la representación en string de las cartas sea correcta.
  - Formato verificado: "valor de palo" (por ejemplo "1 de espadas").


2. Tests del Mazo (`tests/test_mazo.py`)

Objetivo: Asegurar la correcta gestión del mazo de cartas.

- Test de creación
  - Verifica que el mazo contenga exactamente 40 cartas.
  - Comprueba que estén todas las combinaciones válidas de palos y valores.

- Test de mezcla
  - Verifica que el orden de las cartas cambie al mezclar.
  - Asegura que no se pierdan ni dupliquen cartas.

- Test de distribución
  - Comprueba que se entregue el número correcto de cartas.
  - Verifica que las cartas se remuevan del mazo al ser repartidas.
  - Valida el comportamiento cuando el mazo está vacío (excepción).


3. Tests del Bot (`tests/test_bot.py`)

Objetivo: Validar la lógica de decisión del bot.

- Test de decisiones de envido
  - Verifica el comportamiento con diferentes puntos de envido:
    - Con 25 puntos: debe rechazar envido.
    - Con 26 puntos: debe aceptar envido, pero rechazar real envido.
    - Con 29+ puntos: debe aceptar tanto envido como real envido.

- Test de decisiones de truco
  - Valida que acepte truco con dos o más cartas buenas.
  - Verifica que rechace con menos de dos cartas buenas.

- Test de cartas especiales
  - Comprueba la detección correcta de cartas especiales (1 de espadas/basto, 7 de espadas/oro).
  - Verifica el comportamiento con diferentes combinaciones de cartas.


4. Tests de Partida (`tests/test_partida.py`)

Objetivo: Verificar la lógica de alto nivel y las invariantes de `Partida`.

- Test creación de Partida
  - Asegura inicialización correcta de `j1`, `j2`, `puntos_a` y estado inicial de `jugador_mano_actual`.

- Test solo humano vs bot
  - Comprueba que crear una partida con dos Bots o dos Humanos lanza `ValueError`.

- Test alternar mano
  - Verifica que `alternar_mano()` cambia correctamente el jugador mano.

- Test resolver envido
  - Prepara manos concretas y llama a `_resolver_envido()` para comprobar que los puntos se asignan correctamente al ganador.

- Test auxiliar `_otro`
  - Verifica que `_otro(jugador)` devuelve correctamente el oponente.


5. Tests de Envido (`tests/test_envido.py`)

Objetivo: Validar el flujo del módulo `Envido` (resolución, aceptación/rechazo y real envido).

- Test `_resolver_envido_gana_j1`
  - Llama directamente a `_resolver_envido(j1, j2, puntos=2)` y verifica que j1 recibe los puntos correctos.
  - Cubre también desempates por ser mano.

- Test `jugar_envido` cuando mano canta
  - Usa `Bot` para evitar interacción, configura manos y verifica aceptación/rechazo y la asignación correcta de `ENVIDO_VAL`.


6. Tests de Truco (`tests/test_truco.py`)

Objetivo: Comprobar las rutas principales del flujo de Truco (aceptación, rechazo, subidas a retruco/vale cuatro).

- Test nadie canta
  - Verifica que `jugar_truco(False, False)` devuelva `(True, 1)` (se juega por 1 punto).

- Test rechazo de truco
  - Configura manos para que el respondedor rechace y verifica que el cantante reciba 1 punto.

- Test retruco/vale4 flows
  - Cubre subida a retruco y a vale4; verifica comportamiento en aceptación o rechazo (por ejemplo: rechazo a vale4 da 3 puntos al que subió).


7. Tests de Mano (`tests/test_mano.py`)

Objetivo: Verificar reparto de cartas y la integridad del mazo.

- Test repartir da 3 cartas a cada jugador
  - Verifica que `j1.mano` y `j2.mano` tengan 3 cartas y que queden 34 cartas en el mazo.

- Test repartir cartas distintas
  - Confirma que no hay solapamiento entre cartas de ambos jugadores y que cada mano contiene cartas distintas.


8. Tests de Ronda (`tests/test_ronda.py`)

Objetivo: Probar las reglas de resolución de las tres subrondas, empates y reglas especiales (parda la mejor, desempates por primera).

- Test gana por dos rondas
  - Asegura que si un jugador gana dos rondas, la ronda completa termina temprano y el ganador es correcto.

- Test parda la mejor
  - Forza un empate en la primera ronda y verifica que la segunda resuelva por la "parda la mejor" cuando corresponde.

- Test empate en segunda -> desempate por más victorias
  - Cubre que si la segunda ronda resulta en empate, se adjudique al que tenga más victorias acumuladas.

- Test empate en la tercera -> desempate por ganador de la primera
  - Verifica que en empate final se use `ganador_primera` o `jugador_mano_actual` según la regla.


## Cómo ejecutar la suite localmente

- Desde la raíz del proyecto (donde está la carpeta `tests`) ejecutá:

```cmd
python tests\run_tests.py
```

- El runner agrupa todos los módulos de tests y muestra salida detallada (por test) y un resumen final (OK / fallos).


## Notas y recomendaciones

- Los tests combinan pruebas unitarias (métodos puntuales) con pruebas de integración ligera (interacción entre clases como `Envido` y `Partida`).
- Para evitar interacción por consola, los tests usan `Bot` cuando se necesitan decisiones automáticas.
- Los tests fijan manos y órdenes de cartas para obtener comportamiento determinista.
- Si se modifica la heurística del `Bot` (umbral de aceptación, estrategia para cantar retruco/vale4), será necesario actualizar los tests que dependen de esos umbrales.


---

¿Querés que guarde esta explicación también en `README.md` o la exporte como PDF/HTML para presentar? Si querés, también puedo generar una tabla con la lista de archivos de test y el número de pruebas por archivo.