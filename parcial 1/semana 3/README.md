# Semana 3: Programación Tradicional y POO

## Autor

Nayeli Chinkim

## Descripción

Este proyecto compara dos formas de resolver el mismo problema: registrar y mostrar el nombre, la especie y la edad de cuatro mascotas.

- **Programación tradicional:** `programacion_tradicional/tradicional.py` usa funciones, variables y solicita los datos de cuatro mascotas por teclado.
- **Programación orientada a objetos:** `programacion_poo/mascota.py` define la clase `Mascota`, y `programacion_poo/main.py` crea cuatro objetos y ejecuta sus métodos.

Los objetos de ejemplo son Luna (perro, 3 años), Michi (gato, 2 años), Pipo (pájaro, 1 año) y Nube (gato, 4 años).

## Estructura

```text
semana 3/
├── programacion_tradicional/
│   └── tradicional.py
├── programacion_poo/
│   ├── main.py
│   └── mascota.py
└── README.md
```

## Cómo ejecutar

Desde esta carpeta, ejecuta uno de estos comandos:

```bash
python programacion_tradicional/tradicional.py
python programacion_poo/main.py
```

## Reflexión

La programación tradicional organiza las instrucciones en funciones que reciben y devuelven datos. Para este ejemplo, es una solución directa, aunque los datos y las operaciones se mantienen separados.

En la programación orientada a objetos, la clase `Mascota` reúne los atributos (nombre, especie y edad) con los métodos que trabajan con ellos. Cada objeto representa una mascota concreta. Esta organización facilita extender el programa con más mascotas o comportamientos, como mostrar información o hacer un sonido.
