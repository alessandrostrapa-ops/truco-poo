# Documentación Técnica - Juego de Truco

## 1. Introducción
El sistema implementa un juego de truco argentino entre un jugador humano y un bot. La arquitectura está diseñada para manejar las reglas del juego, incluyendo el envido, truco, retruco y vale cuatro, así como las reglas específicas de desempate y "parda la mejor".

## 2. Arquitectura del código

### 2.1 Modelo de Clases

La arquitectura está organizada en las siguientes clases principales:

#### Carta
- **Responsabilidad**: Representa una carta de la baraja española.
- **Atributos**:
  - `palo`: String (espadas, basto, oro, copa)
  - `valor`: Integer (1-7, 10-12)
- **Métodos**:
  - `envido_value()`: Calcula el valor para el envido (0 para 10-12, valor nominal para el resto)
  - `es_buena_truco()`: Determina si es una carta fuerte para el truco
  - `__repr__()`, `__str__()`: Representación en String

#### Mazo
- **Responsabilidad**: Gestiona el mazo de cartas.
- **Atributos**:
  - `cartas`: Lista[Carta]
- **Métodos**:
  - `mezclar()`: Aleatoriza el orden de las cartas
  - `dar(n: int)`: Reparte n cartas del mazo

#### Jugador (Clase Abstracta)
- **Responsabilidad**: Define el comportamiento base de un jugador.
- **Atributos**:
  - `nombre`: Identificador del jugador
  - `puntos`: Puntuación actual
  - `mano`: Lista[Carta]
  - `es_mano`: Boolean
- **Métodos**:
  - `recibir_cartas(cartas)`: Recibe cartas del mazo
  - `mostrar_mano()`: Muestra las cartas actuales
  - `calcular_valor_envido()`: Calcula puntos de envido
  - `cantar_envido()`: Determina si canta envido
  - `responder_envido(oferta_valor)`: Responde a un canto
  - `cantar_truco()`: Determina si canta truco
  - `responder_truco(oferta)`: Responde a un canto
  - `cantar_retruco_o_vale4(actual_valor)`: Responde a subida de apuesta

#### Bot (hereda de Jugador)
- **Responsabilidad**: Implementa la lógica de decisión automatizada.
- **Métodos adicionales**:
  - `conviene_envido()`: Evalúa si conviene cantar/aceptar envido
  - `conviene_real_envido()`: Evalúa si conviene subir a real envido
  - `conviene_truco()`: Evalúa si conviene cantar/aceptar truco
  - `tiene_carta_fuerte()`: Verifica si tiene cartas altas

#### Humano (hereda de Jugador)
- **Responsabilidad**: Maneja la interacción con el usuario.
- **Métodos adicionales**:
  - `_ask_si_no(prompt)`: Solicita entrada s/n al usuario

#### Mano
- **Responsabilidad**: Gestiona una mano completa del juego.
- **Atributos**:
  - `j1`, `j2`: Jugador
  - `mazo`: Mazo
- **Métodos**:
  - `repartir()`: Reparte 3 cartas a cada jugador

#### Ronda
- **Responsabilidad**: Gestiona las tres rondas de cada mano.
- **Atributos**:
  - `jugador_mano_actual`: Jugador que es mano
  - `j1`, `j2`: Jugador
  - `victorias`: Dict[Jugador, int]
  - `ganador_primera`: Jugador
  - `primera_empatada`: Boolean
- **Métodos**:
  - `jugar_ronda()`: Ejecuta las tres rondas
  - `_pedir_carta(jugador, mano)`: Obtiene la carta a jugar
  - `_resolver_empate()`: Aplica reglas de desempate
  - `_resolver_final()`: Determina ganador final

#### Envido
- **Responsabilidad**: Gestiona la fase de envido del juego.
- **Atributos**:
  - `j1`, `j2`: Jugador
  - `mano`: Jugador
  - `ENVIDO_VAL`, `REAL_ENVIDO_VAL`: int
- **Métodos**:
  - `jugar_envido()`: Ejecuta fase completa de envido
  - `_procesar_envido_entre(quien_canta, quien_responde)`
  - `_resolver_envido()`: Compara valores y asigna puntos

#### Truco
- **Responsabilidad**: Gestiona la fase de truco/retruco/vale4.
- **Atributos**:
  - `j1`, `j2`: Jugador
  - `mano`: Jugador
  - `TRUCO_VAL`, `RETRUCO_VAL`, `VALE4_VAL`: int
- **Métodos**:
  - `jugar_truco()`: Ejecuta fase completa de truco
  - `_procesar_truco()`: Maneja cantos y respuestas

#### Partida
- **Responsabilidad**: Coordina el juego completo.
- **Atributos**:
  - `j1`, `j2`: Jugador
  - `puntos_a`: int
  - `jugador_mano_actual`: Jugador
- **Métodos**:
  - `jugar_partida()`: Ejecuta el juego completo
  - `empezar_una_mano()`: Inicia nueva mano
  - `proceso_envido()`, `proceso_truco()`
  - `alternar_mano()`: Cambia el jugador mano

## 3. Diagramas de Secuencia

### 3.1 Flujo de Envido
El diagrama muestra la secuencia cuando se canta envido:
1. El jugador mano evalúa si canta envido
2. Si canta, el otro puede cantar real envido o responder
3. Si hay real envido, el cantante original debe responder
4. Se resuelve comparando valores o por rechazo

```plantuml
@startuml
actor Jugador
participant Partida
participant Envido
participant "Jugador Mano" as Mano
participant "Otro Jugador" as Otro

Jugador -> Partida: empezar_una_mano()
activate Partida

Partida -> Envido: jugar_envido()
activate Envido

Envido -> Mano: cantar_envido()
activate Mano
Mano --> Envido: true
deactivate Mano

Envido -> Otro: responder_envido(2)
activate Otro
Otro --> Envido: true
deactivate Otro

Envido -> Mano: calcular_valor_envido()
activate Mano
Mano --> Envido: 30
deactivate Mano

Envido -> Otro: calcular_valor_envido()
activate Otro
Otro --> Envido: 27
deactivate Otro

Envido -> Mano: puntos += 2
Envido --> Partida: 2
deactivate Envido

Partida --> Jugador
deactivate Partida
@enduml
```

### 3.2 Flujo de Truco con Retruco
Secuencia cuando se canta truco y hay retruco:
1. Jugador canta truco
2. Oponente canta retruco
3. Jugador original decide si acepta o rechaza
4. Se juegan las rondas o termina por rechazo

```plantuml
@startuml
actor Jugador
participant Partida
participant Truco
participant "Jugador 1" as J1
participant "Jugador 2" as J2

Jugador -> Partida: proceso_truco()
activate Partida

Partida -> Truco: jugar_truco()
activate Truco

Truco -> J1: cantar_truco()
activate J1
J1 --> Truco: true
deactivate J1

Truco -> J2: cantar_retruco_o_vale4(2)
activate J2
J2 --> Truco: 3
deactivate J2

Truco -> J1: responder_truco("retruco")
activate J1
J1 --> Truco: true
deactivate J1

Truco --> Partida: (true, 3)
deactivate Truco

Partida --> Jugador
deactivate Partida
@enduml
```

### 3.3 Flujo de una Ronda
Secuencia de una ronda completa:
1. Se reparten cartas
2. Se juegan hasta 3 bazas
3. Se resuelven empates si los hay
4. Se determina ganador

```plantuml
@startuml
actor Jugador
participant Partida
participant Ronda
participant "Jugador 1" as J1
participant "Jugador 2" as J2

Jugador -> Partida: empezar_una_mano()
activate Partida

Partida -> Ronda: jugar_ronda()
activate Ronda

loop 3 veces máximo
    Ronda -> J1: _pedir_carta()
    activate J1
    J1 --> Ronda: carta1
    deactivate J1
    
    Ronda -> J2: _pedir_carta()
    activate J2
    J2 --> Ronda: carta2
    deactivate J2
    
    Ronda -> Ronda: comparar_cartas()
    
    alt empate primera
        Ronda -> Ronda: primera_empatada = true
    else victoria
        Ronda -> Ronda: victorias[ganador] += 1
    end
end

opt victorias[jugador] == 2
    Ronda --> Partida: ganador
end

Ronda -> Ronda: _resolver_final()
Ronda --> Partida: ganador
deactivate Ronda

Partida --> Jugador
deactivate Partida
@enduml
```

### 3.4 Flujo de Reparto
Secuencia del reparto de cartas:
1. Se crea nueva mano
2. Se mezcla el mazo
3. Se reparten 3 cartas a cada jugador

```plantuml
@startuml
actor Jugador
participant Partida
participant Mano
participant Mazo
participant "Jugador 1" as J1
participant "Jugador 2" as J2

Jugador -> Partida: empezar_una_mano()
activate Partida

Partida -> Mano: new Mano(j1, j2)
activate Mano

Mano -> Mazo: mezclar()
activate Mazo
Mazo --> Mano
deactivate Mazo

Mano -> Mazo: dar(3)
activate Mazo
Mazo --> Mano: cartas_j1
deactivate Mazo

Mano -> J1: recibir_cartas(cartas_j1)
activate J1
J1 --> Mano
deactivate J1

Mano -> Mazo: dar(3)
activate Mazo
Mazo --> Mano: cartas_j2
deactivate Mazo

Mano -> J2: recibir_cartas(cartas_j2)
activate J2
J2 --> Mano
deactivate J2

Mano --> Partida
deactivate Mano

Partida --> Jugador
deactivate Partida
@enduml
```

### 3.5 Flujo de Partida Completa
Secuencia de una partida hasta que alguien gana:
1. Se eligen puntos objetivo
2. Se juegan manos hasta alcanzar puntos
3. En cada mano hay envido y truco
4. Se alternan jugadores mano

```plantuml
@startuml
actor Jugador
participant Partida
participant Mano
participant Envido
participant Truco
participant Ronda

Jugador -> Partida: jugar_partida()
activate Partida

Partida -> Partida: _elegir_puntaje_objetivo()

loop mientras no hay ganador
    Partida -> Partida: alternar_mano()
    
    Partida -> Mano: new Mano(j1, j2)
    activate Mano
    Mano -> Mano: repartir()
    Mano --> Partida
    deactivate Mano
    
    Partida -> Envido: jugar_envido()
    activate Envido
    Envido --> Partida: puntos_envido
    deactivate Envido
    
    Partida -> Truco: jugar_truco()
    activate Truco
    Truco --> Partida: (aceptado, puntos_truco)
    deactivate Truco
    
    opt truco aceptado
        Partida -> Ronda: jugar_ronda()
        activate Ronda
        Ronda --> Partida: ganador
        deactivate Ronda
        
        Partida -> Partida: ganador.puntos += puntos_truco
    end
    
    Partida -> Partida: verificar_ganador()
end

Partida --> Jugador: ganador
deactivate Partida
@enduml
```

## 4. Patrones y Decisiones de Diseño

### 4.1 Patrones Utilizados
- **Strategy Pattern**: En la implementación de Jugador (Bot vs Humano)
- **Template Method**: En el flujo de juego de la Partida
- **State Pattern**: En el manejo de estados del juego (envido, truco, rondas)

### 4.2 Decisiones Clave
1. **Separación de Responsabilidades**:
   - Cada fase del juego tiene su propia clase (Envido, Truco, Ronda)
   - La lógica de decisión del Bot está encapsulada
   
2. **Manejo de Estado**:
   - Estado del juego distribuido entre clases especializadas
   - Uso de atributos para tracking (primera_empatada, ganador_primera)

3. **Extensibilidad**:
   - Fácil agregar nuevos tipos de jugadores
   - Valores configurables para puntos (envido, truco, etc.)

### 4.3 Puntos de Mejora Potencial
1. Implementar persistencia de partidas
2. Agregar más estrategias de Bot
3. Soporte para variantes del juego