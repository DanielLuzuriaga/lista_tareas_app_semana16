\# 📋 Lista de Tareas - Aplicación GUI con Tkinter



\## 🎓 Universidad Estatal Amazónica  

\*\*Autor:\*\* Daniel Luzuriaga  

\*\*Asignatura:\*\* Programación Orientada a Objetos  

\*\*Semana:\*\* 16  



\---



\## 📌 Descripción



Mi aplicación de escritorio desarrollada en Python utilizando Tkinter, que permite gestionar tareas diarias mediante una interfaz gráfica interactiva.



Esta versión corresponde a la mejora del sistema de la Semana 15, incorporando atajos de teclado para optimizar la experiencia del usuario sin romper la arquitectura modular por capas.



\---



\## 🏗 Arquitectura del Proyecto



El sistema está desarrollado bajo una arquitectura modular por capas:



lista\_tareas\_app/  

│  

├── main.py  

├── modelos/  

│   └── tarea.py  

├── servicios/  

│   └── tarea\_servicio.py  

└── ui/  

&#x20;   └── app\_tkinter.py  



\### 🔹 Capas del sistema



\- \*\*Modelo:\*\* Representa la entidad `Tarea`.

\- \*\*Servicios:\*\* Contiene la lógica del negocio.

\- \*\*UI:\*\* Maneja la interfaz gráfica con Tkinter.

\- \*\*Main:\*\* Punto de entrada del sistema.



Se mantiene una clara separación de responsabilidades, evitando mezclar lógica de negocio con la interfaz.



\---



\## ⚙ Funcionalidades



✔ Agregar tareas  

✔ Marcar tareas como completadas  

✔ Eliminar tareas  

✔ Visualización de tareas pendientes (✘) y completadas (✔)  

✔ Eventos mediante botones usando `command`  

✔ Eventos de teclado usando `.bind()`  



\---



\## ⌨ Atajos de Teclado Implementados



| Tecla | Acción |

|-------|--------|

| Enter | Agregar tarea |

| C | Marcar como completada |

| Delete | Eliminar tarea |

| Escape | Cerrar aplicación |



\---



\## 🧠 Mejoras Implementadas en Semana 16



\- Implementación de manejadores de eventos con `.bind()`

\- Mejora en la interacción del usuario mediante atajos de teclado

\- Conservación estricta de la arquitectura por capas

\- Código completamente comentado y documentado

\- Inclusión de información institucional en la interfaz



\---



\## 📚 Tecnologías Utilizadas



\- Python 3

\- Tkinter

\- Git

\- GitHub



\---



\## 📌 Conclusión



El sistema realizado demuestra una evolución funcional respecto a la versión anterior, incorporando eventos de teclado para optimizar la experiencia del usuario sin alterar la arquitectura establecida.  



Además se mantiene una correcta separación entre modelo, servicios e interfaz gráfica, cumpliendo con los principios de organización y modularidad trabajados en clase.



