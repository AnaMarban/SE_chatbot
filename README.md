# SE Chatbot - Sistema Experto de Estudio

## Descripción

Este proyecto es un chatbot interactivo diseñado como un Sistema Experto (SE) para el estudio de conceptos lógicos básicos. Utiliza una interfaz gráfica de usuario (GUI) construida con Tkinter para proporcionar una experiencia de chat amigable. El chatbot responde preguntas basadas en una base de conocimiento predefinida sobre proposiciones lógicas y permite a los usuarios enseñar nuevas respuestas para preguntas no conocidas.

El sistema carga conocimientos desde archivos JSON y utiliza técnicas de coincidencia de texto para encontrar respuestas relevantes.

## Características Principales

- **Base de Conocimiento Expandible**: Incluye definiciones de operadores lógicos como proposición, negación, conjunción, disyunción e implicación.
- **Aprendizaje Interactivo**: Si el chatbot no sabe una respuesta, pide al usuario que la proporcione y la guarda para futuras consultas.
- **Coincidencia de Patrones**: Utiliza coincidencia de subcadenas para relacionar preguntas con respuestas.
- **Herramienta Destacada: SequenceMatcher de difflib**: Esta herramienta es fundamental para mejorar la búsqueda de palabras relacionadas con las definiciones propuestas. SequenceMatcher, parte del módulo `difflib` de Python, permite realizar comparaciones de similitud entre cadenas de texto. En lugar de requerir coincidencias exactas, SequenceMatcher calcula un ratio de similitud (entre 0 y 1) basado en secuencias comunes, lo que facilita encontrar respuestas incluso si la pregunta del usuario no coincide exactamente con los patrones definidos. Esto hace que el chatbot sea más flexible y tolerante a variaciones en el lenguaje natural, mejorando significativamente la experiencia del usuario al buscar definiciones relacionadas.

## Requisitos

- Python 3.6 o superior
- Tkinter (incluido en la instalación estándar de Python en la mayoría de sistemas)
- Módulos estándar: `json`, `os`, `re`, `tkinter`, `difflib` (para futuras mejoras con SequenceMatcher)

## Instalación

1. Clona o descarga el repositorio en tu máquina local.
2. Asegúrate de tener Python instalado.
3. Ejecuta el script principal:

   ```bash
   python se_chatbot_gui.py
   ```

No se requieren dependencias externas adicionales, ya que utiliza solo módulos estándar de Python.

## Uso

1. Al iniciar la aplicación, verás un chat con mensajes de bienvenida.
2. Escribe tus preguntas en el campo de entrada y presiona "Enviar" o Enter.
3. El chatbot responderá basado en la base de conocimiento.
4. Si no conoce la respuesta, te pedirá que la proporciones, y la guardará para futuras interacciones.
5. Usa "Limpiar" para reiniciar el chat.

### Ejemplos de Preguntas

- "¿Qué es una proposición?"
- "¿Qué es negación?"
- "¿Qué es conjunción?"
- Preguntas personalizadas que enseñes al bot.

## Estructura de Archivos

- `se_chatbot_gui.py`: Script principal con la GUI y lógica del chatbot.
- `conocimiento.json`: Base de conocimiento predefinida con intenciones y respuestas sobre lógica.
- `kb_usuario.json`: Base de conocimiento de usuario, donde se almacenan respuestas aprendidas.

## Futuras Mejoras

- Integrar SequenceMatcher para coincidencia fuzzy en lugar de subcadenas exactas.
- Expandir la base de conocimiento con más temas.
- Añadir persistencia avanzada o base de datos.
- Implementar más operadores lógicos y conceptos avanzados.

## Contribución

Si deseas contribuir, puedes modificar los archivos JSON para añadir más conocimientos o mejorar la lógica en el código Python.

## Licencia

Este proyecto es de código abierto. Úsalo y modifícalo según tus necesidades.