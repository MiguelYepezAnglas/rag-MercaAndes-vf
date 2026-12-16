"""Chat web del asistente de MercaAndes. Ejecutar con: streamlit run app.py"""
import streamlit as st

import estilo

MAX_PREGUNTAS = 20          # por conversación, para cuidar los créditos de la API
EJEMPLOS = ["¿Cuánto cuesta el envío a Cusco?",
            "How many days do I have to return my purchase?",
            "Quantos meses de garantia tem um notebook AndesTech?",
            "Pagué con Yape, ¿cuándo me devuelven mi dinero?"]

st.set_page_config(page_title="Asistente MercaAndes", page_icon=":material/shopping_bag:")
estilo.aplicar()

# ---------- Claves ----------
necesarias = ["GEMINI_API_KEY", "QDRANT_URL", "QDRANT_API_KEY"]
try:
    if st.secrets.get("PROVEEDOR") == "openrouter":
        necesarias.append("OPENROUTER_API_KEY")
    faltan = [c for c in necesarias if not st.secrets.get(c)]
except FileNotFoundError:
    faltan = necesarias
if faltan:
    st.error("Faltan claves en Secrets: " + ", ".join(faltan))
    st.stop()

with st.spinner("Conectando con los documentos..."):
    import rag                      # se carga una sola vez y queda en memoria


def nueva_conversacion():
    st.session_state.mensajes = []


if "mensajes" not in st.session_state:
    nueva_conversacion()
mensajes = st.session_state.mensajes

# ---------- Barra lateral ----------
with st.sidebar:
    st.header("Tu compra")
    pais = st.selectbox("¿En qué país compraste?", list(rag.PAISES), on_change=nueva_conversacion)
    st.button("Nueva conversación", on_click=nueva_conversacion, width="stretch")
    st.divider()
    ver_detalle = st.toggle("Ver detalle técnico")
    st.caption("MercaAndes es una empresa ficticia. Proyecto del curso Trabajo con Datos Específicos de LLM.")

# ---------- Conversación ----------
portada = st.empty()
with portada:
    estilo.cabecera(corta=bool(mensajes))


def mostrar(m, n):
    es_cliente = m["rol"] == "cliente"
    avatar = estilo.AVATAR_CLIENTE if es_cliente else estilo.AVATAR_ASISTENTE
    with st.container(key=f"{m['rol']}_{n}"), st.chat_message("user" if es_cliente else "assistant", avatar=avatar):
        st.markdown(m["texto"].replace("$", r"\$"))          # evita que "R$ ... R$" se lea como fórmula
        d = m.get("detalle")
        if not d:
            return
        estilo.datos(d, pais)
        if d["fuentes"]:
            titulos = dict.fromkeys(f["titulo"] for f in d["fuentes"])
            st.caption("Fuente: " + " · ".join(titulos))
        if ver_detalle:
            with st.expander("Detalle técnico"):
                st.json({c: d[c] for c in ["idioma", "tema", "consulta", "recuperados", "derivar", "segundos"]})
                for f in d["fuentes"]:
                    st.text(f"[{f['id']}] {f['texto']}")


for n, m in enumerate(mensajes):
    mostrar(m, n)

derivado = bool(mensajes) and mensajes[-1].get("detalle", {}).get("derivar", False)
limite = len(mensajes) >= 2 * MAX_PREGUNTAS
if derivado:
    st.info("Esta consulta pasa a un asesor. Para hacer otra, inicia una nueva conversación.")
elif limite:
    st.info("Llegaste al límite de preguntas. Inicia una nueva conversación para continuar.")

elegida = None
if not mensajes:
    zona = st.empty()
    with zona.container():
        columnas = st.columns(2)
        for n, ejemplo in enumerate(EJEMPLOS):
            if columnas[n % 2].button(ejemplo, key=f"ejemplo_{n}", width="stretch"):
                elegida = ejemplo

pregunta = st.chat_input("Escribe tu consulta", disabled=derivado or limite, max_chars=500) or elegida
if pregunta:
    if not mensajes:
        zona.empty()
        with portada:
            estilo.cabecera(corta=True)
    mostrar({"rol": "cliente", "texto": rag.enmascarar(pregunta)}, len(mensajes))
    historial = [{"rol": m["rol"], "texto": m["texto"]} for m in mensajes]
    try:
        with st.spinner("Buscando la respuesta..."):
            r = rag.asistente(pregunta, historial, pais)
    except Exception as error:
        print("Error del asistente:", repr(error))             # el detalle queda en los logs
        st.error("No pude responder en este momento. Espera un minuto y vuelve a intentarlo.")
        st.stop()
    mensajes.append({"rol": "cliente", "texto": r["pregunta"]})          # ya sin datos personales
    mensajes.append({"rol": "asistente", "texto": r["respuesta"], "detalle": r})
    st.rerun()
