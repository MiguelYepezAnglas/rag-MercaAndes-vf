# Asistente MercaAndes

Chat web que responde consultas de clientes con los documentos de la colección `mercaandes_pipeline` en Qdrant. Responde en el idioma del cliente y filtra por el país donde compró.

| Archivo | Qué hace |
|---|---|
| `app.py` | La pantalla: chat, selector de país y detalle técnico |
| `rag.py` | El motor: búsqueda, prompts y respuesta |
| `estilo.py` | El aspecto: colores, cabecera y avatares |
| `.streamlit/config.toml` | El tema oscuro y las fuentes. Súbelo a GitHub |
| `requirements.txt` | Librerías |
| `secrets_ejemplo.toml` | Plantilla de las claves |

Antes de usarla, la colección debe existir en Qdrant. Se crea con el notebook Pipeline_RAG_MercaAndes. La app solo la lee.

## 1. Probar en tu computadora

1. Copia `secrets_ejemplo.toml` en la carpeta `.streamlit` con el nombre `secrets.toml`.
2. Pon tus claves en ese archivo.
3. Ejecuta:

```
pip install -r requirements.txt
streamlit run app.py
```

## 2. Publicar en Streamlit Community Cloud

1. Sube estos archivos a un repositorio de GitHub. **No subas `secrets.toml`.**
2. Entra a https://share.streamlit.io con tu cuenta de GitHub y elige **Create app**.
3. Elige el repositorio, la rama `main` y el archivo `app.py`.
4. En **Advanced settings**, elige Python 3.13 y pega tus claves en **Secrets**, con el formato de `secrets_ejemplo.toml`.
5. Guarda y despliega. La app queda con una dirección `https://....streamlit.app`.

## Claves

- `PROVEEDOR = "gemini"` usa solo la clave de Gemini. `PROVEEDOR = "openrouter"` usa OpenRouter para el chat; los embeddings siguen con Gemini.
- En Qdrant, crea una clave de solo lectura para la app.
- La app es pública y gasta tus créditos. El límite de 20 preguntas es por conversación y se reinicia al recargar, así que pon también un límite de gasto en tu proveedor.

## Si algo falla

| Problema | Qué revisar |
|---|---|
| "Faltan claves en Secrets" | El nombre de cada clave y las comillas |
| Error al conectar con los documentos | Que el clúster de Qdrant esté activo y que la URL y la clave sean correctas |
| "No pude responder en este momento" | Los logs de la app. Si dice 429, llegaste al límite de llamadas: espera un minuto |

## Usarla con tus documentos

1. Crea tu colección con el notebook. Cada fragmento debe guardar `id`, `titulo`, `texto`, `pais` y `audiencia`, y `pais` y `audiencia` deben tener índice en Qdrant.
2. Cambia `COLECCION` en Secrets.
3. En `rag.py`, cambia `PAISES`, `BANCO_EJEMPLOS`, `REGLAS_TEMA` y los prompts.
4. En `app.py`, cambia las preguntas de ejemplo. En `estilo.py`, el nombre, los colores y `COLOR_TEMA` (debe tener los mismos temas que `REGLAS_TEMA`).
