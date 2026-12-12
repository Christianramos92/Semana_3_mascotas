# Semana 3: Programación Tradicional vs. Programación Orientada a Objetos (POO)

## Estudiante
Christian Paúl Ramos Rosario

## Descripción de la actividad desarrollada
Esta actividad corresponde a la Semana 3 de la asignatura Programación Orientada a Objetos en la Universidad Estatal Amazónica. Consiste en desarrollar un sistema de gestión de mascotas en Python mediante dos enfoques distintos, manejando al menos nombre, especie y edad, además del comportamiento de sonido:

* *Programación Tradicional (programacion_tradicional/tradicional.py):* implementada con variables y funciones procedimentales, solicitando los datos por teclado y mostrando la información organizada sin utilizar clases ni objetos.
* *Programación Orientada a Objetos (programacion_poo/mascota.py y programacion_poo/main.py):* estructurada mediante la clase Mascota con sus atributos y métodos (mostrar_informacion y hacer_sonido), creando al menos dos objetos desde main.py y ejecutando sus métodos para mostrar sus datos.

## Estructura del proyecto
Semana_3_mascotas/
├── programacion_tradicional/
│   └── tradicional.py
├── programacion_poo/
│   ├── mascota.py
│   └── main.py
└── README.md

## Diferencias encontradas entre Programación Tradicional y POO
* *Organización del código:* la programación tradicional separa la lógica en funciones que reciben y pasan datos sueltos, mientras que la POO agrupa los datos (atributos) y los comportamientos (métodos) dentro de una clase (Mascota) para instanciar objetos.
* *Manejo de múltiples elementos:* en POO es más directo crear y mostrar varias mascotas independientes con su propio estado y sonido, mientras que el enfoque tradicional resulta sencillo para flujos secuenciales y lectura por consola.
* *Mantenimiento y escalabilidad:* encapsular la lógica en clases y métodos facilita leer, ampliar y mantener el código conforme crece el programa.
*