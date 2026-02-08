# ¿Por qué la Arquitectura en Capas?


Cuando empecé con este proyecto, lo primero que hice fue crear todo en un solo archivo. Necesitaba entender bien la lógica de negocio, ver qué necesitaba realmente la aplicación y cómo iban a interactuar las diferentes partes. Fue mi forma de "pensar en código" y plantearme el problema.

## La Decisión del cambio

Una vez tuve clara la lógica, tomé la decisión de reestructurar todo usando una arquitectura en capas. Llevo un tiempo estudiando estas arquitecturas y quería poner en práctica lo que estoy aprendiendo. Una cosa es leer sobre Clean Architecture y otra muy distinta es enfrentarte a implementarla tú mismo. Necesitaba ese "ensayo y error" para entenderla de verdad.
Además en la entrevista hablamos bastante sobre estas prácticas de arquitectura de software. Me pareció una buena oportunidad para demostrar que no solo conozco la teoría, sino que puedo aplicarla en un proyecto real.

## Lo que he conseguido practicando

Al reestructurar el código, he practicado:
- **Clean Architecture**: Separando las capas y definiendo bien las dependencias.
- **Separación de responsabilidades**: Cada pieza hace lo suyo y nada más.
- **Inyección de dependencias**: Para que los componentes no estén acoplados entre sí.

## Mi enfoque durante el desarrollo

Mientras desarrollaba, mi cabeza estaba en tres cosas fundamentales:

- **Que sea fácil de mantener**: Porque sé que volver a un código después de un tiempo puede ser un infierno si no está bien organizado y comentado.
- **Que sea reutilizable**: Si mañana necesito algo similar, quiero poder aprovechar partes del código.
- **Que sea escalable**: La aplicación puede crecer, y quiero que la estructura lo permita sin tener que rehacer todo

Para conseguirlo, fui dividiendo las responsabilidades poco a poco, asegurándome de que cada parte del código tuviera un propósito claro y no se metiera en cosas que no le correspondían.

---