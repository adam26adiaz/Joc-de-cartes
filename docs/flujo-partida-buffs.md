# Flujo de partida por turnos y buffs

Documento técnico para el equipo. Define cómo funciona una partida por turnos en tiempo real y cómo funcionan los buffs. Los valores se pueden ajustar más adelante.

## 1. Flujo de partida por turnos

### Pasos de una partida

1. **Crear:** un jugador crea la partida con su mazo activo. La partida queda en estado `esperando`.
2. **Unirse:** otro jugador se une a una partida abierta, o es retado por su nombre de usuario.
3. **Empezar:** al unirse el segundo jugador, el servidor baraja los mazos, reparte la mano inicial y decide quién empieza. La partida pasa a `en_curso`.
4. **Jugar:** ambos jugadores permanecen conectados durante la partida. Cada jugador dispone de 30 segundos para completar su turno. El servidor valida cada acción y guarda el estado en MySQL.
5. **Terminar:** gana quien deja la vida del rival a 0. La partida pasa a `terminada`.
6. **Abandono:** si un jugador no completa su turno en 30 segundos, pierde automáticamente y su oponente gana. La partida pasa a `abandonada`.

### Datos acordados

| **Qué** | **Valor** |
| --- | --- |
| Estados de partida | `esperando`, `en_curso`, `terminada`, `abandonada` |
| Tiempo máximo por turno | 30 segundos |
| Partidas simultáneas por jugador | máximo 1 |
| Consulta del estado desde el cliente | cada pocos segundos (sin WebSockets) |
| Estado de la partida | JSON guardado en MySQL |
| Información oculta al rival | la mano y el mazo |

## 2. Buffs

### Cuándo salen

- Al inicio de cada **ronda** (una ronda termina cuando han jugado los dos jugadores).
- Aparecen **3 buffs aleatorios sin repetir**.
- El jugador elige **1** antes de actuar.
- El estado de la partida guarda un "buff pendiente" hasta que el jugador elige.

### Lista inicial

| **Buff** | **Efecto** | **Rareza** |
| --- | --- | --- |
| Fuerza | +5 de ataque a una carta en juego | común |
| Resistencia | +20 PV a una carta en juego | común |
| Curación | El jugador recupera 20 PV | común |
| Inspiración | Robas 1 carta extra del mazo | rara |
| Armadura | +5 de defensa a una carta en juego | rara |
| Golpe certero | El primer ataque del turno hace +10 de daño | épica |

Los buffs raros y épicos salen con menos probabilidad. El catálogo se podrá editar desde el panel de administración.