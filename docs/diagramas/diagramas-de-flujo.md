# Diagramas de flujo

GitHub muestra estos diagramas como imagen al abrir el archivo. Para exportarlos a PNG
se puede pegar cada bloque en https://mermaid.live.

## 1. Menú principal

```mermaid
flowchart TD
    A([Inicio]) --> B[marcador = 0 ganadas, 0 perdidas, 0 puntos]
    B --> C[/Mostrar menú/]
    C --> D[/Leer opción/]
    D --> E{¿Opción?}
    E -- 1 --> F[Jugar partida] --> C
    E -- 2 --> G[/Mostrar instrucciones/] --> C
    E -- 3 --> H[/Mostrar marcador/] --> C
    E -- 0 --> I[/Mostrar marcador final/] --> Z([Fin])
    E -- Otra --> J[/Opción no válida/] --> C
```

## 2. Elegir categoría

```mermaid
flowchart TD
    A([Inicio]) --> B[/Mostrar categorías numeradas/]
    B --> C[/Leer número/]
    C --> D{¿Número dentro del rango?}
    D -- No --> E[/Opción no válida/] --> C
    D -- Sí --> F{¿Eligió Al azar?}
    F -- Sí --> G[Categoría aleatoria]
    F -- No --> H[Categoría elegida]
    G --> I[Palabra aleatoria de la categoría]
    H --> I
    I --> Z([Fin])
```

## 3. Partida

```mermaid
flowchart TD
    A([Inicio]) --> B[Elegir categoría y palabra secreta]
    B --> C{¿Ganó o perdió?}
    C -- No --> D[/Mostrar dibujo, palabra con guiones y letras falladas/]
    D --> E[/Leer letra o palabra/]
    E --> F[Procesar turno]
    F --> C
    C -- Ganó --> G[puntos = intentos restantes × 10]
    G --> H[/¡Ganaste!/] --> Z([Fin])
    C -- Perdió --> I[/Perdiste, mostrar la palabra/] --> Z
```

## 4. Procesar un turno

```mermaid
flowchart TD
    A([Inicio]) --> B[Pasar a mayúsculas y quitar tildes]
    B --> C{¿Está vacío?}
    C -- Sí --> V[/Escribe una letra/] --> Z([Fin])
    C -- No --> D{¿Solo letras A-Z o Ñ?}
    D -- No --> W[/Entrada no válida/] --> Z
    D -- Sí --> E{¿Más de una letra?}
    E -- Sí --> F{¿Es la palabra secreta?}
    F -- Sí --> G[Descubrir todas las letras] --> Z
    F -- No --> H[errores = errores + 1] --> Z
    E -- No --> I{¿Letra ya usada?}
    I -- Sí --> X[/Ya usaste esa letra/] --> Z
    I -- No --> J{¿Está en la palabra?}
    J -- Sí --> K[Agregar a acertadas] --> Z
    J -- No --> L[Agregar a falladas y errores = errores + 1] --> Z
```

## 5. ¿Ganó? (bucle por cada letra)

```mermaid
flowchart TD
    A([Inicio]) --> B{¿Quedan letras de la palabra por revisar?}
    B -- No --> C([Ganó = Verdadero])
    B -- Sí --> D[Tomar siguiente letra]
    D --> E{¿La letra fue acertada?}
    E -- Sí --> B
    E -- No --> F([Ganó = Falso])
```

## 6. Mostrar progreso de la palabra (bucle)

```mermaid
flowchart TD
    A([Inicio]) --> B[resultado = vacío]
    B --> C{¿Quedan letras?}
    C -- No --> G([Mostrar resultado])
    C -- Sí --> D{¿Letra acertada?}
    D -- Sí --> E[Agregar la letra] --> C
    D -- No --> F[Agregar _] --> C
```
