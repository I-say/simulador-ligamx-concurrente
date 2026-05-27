# Liga MX Concurrent Match Simulator

> Python concurrency project that simulates Liga MX matchdays with multiple games running at the same time.  
> Proyecto de concurrencia en Python que simula jornadas de Liga MX con varios partidos ejecutandose al mismo tiempo.

---

## Overview | Descripcion

### English

Liga MX Concurrent Match Simulator is a simple educational Python project focused on concurrency and multithreading.

The program simulates Liga MX matchdays. Each match is executed as a concurrent task, generates a random score, and sends the result to a shared results system. The user can interact with the program through a terminal menu to create, view, repeat, and delete matchdays.

This project was created to practice:

- `threading`
- `ThreadPoolExecutor`
- `Queue`
- `Lock`
- `Event`
- Modular Python files
- Basic terminal menus

---

### Espanol

Liga MX Concurrent Match Simulator es un proyecto educativo sencillo en Python enfocado en programacion concurrente y multihilos.

El programa simula jornadas de Liga MX. Cada partido se ejecuta como una tarea concurrente, genera un marcador aleatorio y manda el resultado a un sistema compartido de resultados. El usuario puede usar un menu en terminal para crear, ver, repetir y borrar jornadas.

Este proyecto fue creado para practicar:

- `threading`
- `ThreadPoolExecutor`
- `Queue`
- `Lock`
- `Event`
- Modulos en Python
- Menus basicos en terminal

---

## Features | Caracteristicas

| English | Espanol |
|---|---|
| Liga MX matchday simulation | Simulacion de jornadas de Liga MX |
| Random match results | Resultados aleatorios por partido |
| Multiple matches running at the same time | Varios partidos ejecutandose al mismo tiempo |
| Terminal menu | Menu en terminal |
| Matchday history | Historial de jornadas |
| General league table | Tabla general |
| Repeat a saved matchday | Repetir una jornada guardada |
| Delete one matchday | Borrar una jornada |
| Delete all matchdays | Borrar todas las jornadas |
| Thread-safe result handling | Manejo seguro de resultados con hilos |
| Modular project structure | Estructura organizada en varios archivos |

---

## Technologies Used | Tecnologias Utilizadas

```txt
Python 3
threading
concurrent.futures.ThreadPoolExecutor
queue.Queue
threading.Lock
threading.Event
random
time
```

---

## How Results Are Generated | Como Se Generan Los Resultados

### English

The results are generated randomly.  
The project does not use real Liga MX results and does not connect to the internet.

Inside `partidos.py`, the program uses:

```python
random.randint(0, 5)
```

This means each team can score between 0 and 5 goals. Because of this, every execution can produce different scores and a different league table.

### Espanol

Los resultados se generan de manera aleatoria.  
El proyecto no usa resultados reales de Liga MX y no se conecta a internet.

Dentro de `partidos.py`, el programa usa:

```python
random.randint(0, 5)
```

Esto significa que cada equipo puede anotar entre 0 y 5 goles. Por eso, cada ejecucion puede mostrar marcadores y tabla general diferentes.

---

## Project Structure | Estructura Del Proyecto

```txt
simulador_futbol_concurrente/
│
├── main.py
├── equipos.py
├── jornadas.py
├── partidos.py
├── tabla.py
├── Reporte_Simulador_LigaMX_Miguel_Isay.docx
├── .gitignore
└── README.md
```

| File | Description |
|---|---|
| `main.py` | Main menu and program coordination |
| `equipos.py` | Liga MX teams and match creation |
| `jornadas.py` | Matchday creation, history, and selection |
| `partidos.py` | Match simulation and random scores |
| `tabla.py` | General league table logic |
| `Reporte_Simulador_LigaMX_Miguel_Isay.docx` | Student-style project report |

---

## Menu Options | Opciones Del Menu

```txt
SIMULADOR LIGA MX
1. Simular nueva jornada
2. Ver jornadas
3. Ver tabla general
4. Repetir una jornada
5. Borrar una jornada
6. Borrar todo
7. Salir
```

---

## How To Run | Como Ejecutar

### 1. Clone or download the project

```bash
git clone <repository-url>
```

### 2. Enter the project folder

```bash
cd simulador_futbol_concurrente
```

### 3. Run the program

```bash
python3 main.py
```

On Windows, you can also try:

```bash
python main.py
```

---

## Concurrency Explanation | Explicacion De Concurrencia

### English

The program uses concurrency when simulating matches. Instead of playing one match at a time, several matches run at the same time.

- `ThreadPoolExecutor` runs several matches concurrently.
- `threading.Thread` creates a separate thread to receive results.
- `Queue` safely passes match results between threads.
- `Lock` protects the shared results list.
- `Event` makes all matches wait for the start signal.

### Espanol

El programa usa concurrencia al simular los partidos. En vez de jugar un partido, esperar a que termine y luego jugar el siguiente, varios partidos se ejecutan al mismo tiempo.

- `ThreadPoolExecutor` ejecuta varios partidos de forma concurrente.
- `threading.Thread` crea un hilo separado para recibir resultados.
- `Queue` pasa los resultados entre hilos de forma segura.
- `Lock` protege la lista compartida de resultados.
- `Event` hace que todos los partidos esperen la senal de inicio.

---

## Example Output | Ejemplo De Salida

```txt
SIMULADOR LIGA MX
1. Simular nueva jornada
2. Ver jornadas
3. Ver tabla general
4. Repetir una jornada
5. Borrar una jornada
6. Borrar todo
7. Salir
Elige una opcion: 1

Jornada 1

Los partidos iniciaran en 2 segundos...

Inicia: America vs Atlas
Inicia: Cruz Azul vs Guadalajara
Final: America 2 - 1 Atlas
Final: Cruz Azul 0 - 3 Guadalajara

TABLA DE POSICIONES
------------------------------------------------
Equipo              PJ  GF  GC  PTS
------------------------------------------------
Guadalajara          1   3   0    3
America              1   2   1    3
Atlas                1   1   2    0
Cruz Azul            1   0   3    0
```

---

## Educational Purpose | Proposito Educativo

### English

This project was made for a programming class to demonstrate how concurrency can be applied to a simple real-life idea: several football matches happening at the same time.

### Espanol

Este proyecto fue hecho para una clase de programacion con el objetivo de demostrar como se puede aplicar la concurrencia a una idea sencilla de la vida real: varios partidos de futbol ocurriendo al mismo tiempo.

---

## Author | Autor

```txt
Miguel Isay Morales Cortes
Codigo: 211033342
Materia: Programacion 3
Profesor: JORGE OCTAVIO VIZCAINO GUAJARDO
```
