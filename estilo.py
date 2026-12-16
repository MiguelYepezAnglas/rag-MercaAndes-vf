"""Aspecto de la app: colores, cabecera y avatares. No tiene lógica del asistente."""
import base64
import random

import streamlit as st

ROSA, CIAN, AMARILLO = "#FF3D9A", "#35E0F2", "#FFD166"

COLOR_TEMA = {"saludo": "#B9A7FF", "devoluciones": ROSA, "envios": CIAN, "pagos": AMARILLO,
              "mercapuntos": "#8DF59B", "garantias": "#FF9F5A", "otro": "#B9A7FF"}
NOMBRE_TEMA = {"envios": "envíos", "mercapuntos": "MercaPuntos", "garantias": "garantías", "otro": "otra consulta"}

# ---------- Avatares ----------
AVATAR_ASISTENTE = f"""<svg viewBox="0 0 48 48" width="48" height="48">
<rect width="48" height="48" rx="6" fill="#0C0722"/>
<path d="M9 8 L18 16 H30 L39 8 V30 Q39 41 24 41 Q9 41 9 30 Z" fill="#2A1C66" stroke="{CIAN}" stroke-width="2.5" stroke-linejoin="round"/>
<rect x="14" y="22" width="7" height="7" fill="{AMARILLO}"/><rect x="27" y="22" width="7" height="7" fill="{AMARILLO}"/>
<path d="M21 34 L24 36 L27 34" fill="none" stroke="{ROSA}" stroke-width="2.5"/></svg>"""

AVATAR_CLIENTE = f"""<svg viewBox="0 0 48 48" width="48" height="48">
<rect width="48" height="48" rx="6" fill="#0C0722"/>
<path d="M12 18 H36 L33 39 H15 Z" fill="#4A1445" stroke="{ROSA}" stroke-width="2.5" stroke-linejoin="round"/>
<path d="M18 18 V14 Q18 8 24 8 Q30 8 30 14 V18" fill="none" stroke="{ROSA}" stroke-width="2.5"/></svg>"""

# ---------- Estilos ----------
CSS = f"""<style>
.stMainBlockContainer {{ padding-top: 3.5rem; max-width: 820px; }}
header[data-testid="stHeader"] {{ background: transparent; }}

.cabecera {{ position: relative; overflow: hidden; border: 1px solid #43318A; border-radius: 6px; height: 290px; background: #160B3D; }}
.cabecera.corta {{ height: 112px; }}
.cabecera img {{ position: absolute; left: 0; bottom: 0; width: 100%; height: 290px; max-width: none; display: block; }}
.cabecera.corta img {{ bottom: -112px; }}
.cabecera .texto {{ position: absolute; left: 28px; top: 24px; max-width: 58%; }}
.cabecera .nombre {{ font-family: "Chakra Petch", sans-serif; font-weight: 700; font-size: 46px; line-height: 1;
    margin: 0; padding: 0; color: #fff; text-shadow: 0 0 22px {ROSA}; }}
.cabecera p {{ margin: 12px 0 0; font-size: 15px; line-height: 1.5; color: #E3DAFF; }}
.cabecera.corta .nombre {{ font-size: 30px; }}
.cabecera.corta .texto {{ top: 22px; }}
.cabecera.corta p {{ margin-top: 8px; font-size: 14px; }}

[class*="st-key-ejemplo"] button {{ width: 100%; min-height: 64px; justify-content: flex-start; text-align: left;
    background: #1E1448; border: 1px solid #43318A; border-left: 4px solid {CIAN}; }}
[class*="st-key-ejemplo"] button * {{ white-space: normal; overflow: visible; text-align: left; justify-content: flex-start; }}
[class*="st-key-ejemplo"] button:hover, [class*="st-key-ejemplo"] button:focus-visible {{
    background: #2A1C66; border-color: {CIAN}; color: #fff; box-shadow: 0 0 18px #35E0F255; }}

[class*="st-key-cliente"] [data-testid="stChatMessage"] {{ background: #3A1150; border-right: 4px solid {ROSA};
    width: fit-content; max-width: 85%; margin-left: auto; padding: 12px 16px; }}
[class*="st-key-asistente"] [data-testid="stChatMessage"] {{ background: #1A1140; border-left: 4px solid {CIAN}; padding: 14px 16px; }}

.datos {{ display: flex; flex-wrap: wrap; gap: 8px; font-size: 13px; }}
.datos span {{ padding: 3px 10px; border: 1px solid #5A46A8; border-radius: 3px; color: #D9CFFF; }}
.datos .tema {{ font-weight: 600; color: #120B2E; border: 0; }}

[data-testid="stChatInput"] > div {{ border: 1px solid {ROSA}; box-shadow: 0 0 20px #FF3D9A40; }}

@media (max-width: 640px) {{
  .cabecera .texto {{ max-width: 82%; left: 18px; }}
  .cabecera .nombre {{ font-size: 34px; }}
  .cabecera:not(.corta) {{ height: 220px; }}
  .cabecera:not(.corta) img {{ bottom: -100px; }}
  .cabecera.corta .nombre {{ font-size: 22px; }}
  .cabecera p {{ display: none; }}
}}
</style>"""


# ---------- Cabecera: cerros de noche con luces y el gato vigía ----------
def _paisaje():
    azar = random.Random(7)                  # semilla fija: el dibujo siempre es igual
    cerro = [(0, 215), (90, 165), (170, 205), (290, 135), (400, 200), (500, 150), (600, 178), (690, 178), (820, 110)]

    def altura(x):
        for (x1, y1), (x2, y2) in zip(cerro, cerro[1:]):
            if x1 <= x <= x2:
                return y1 + (y2 - y1) * (x - x1) / (x2 - x1)

    luces = ""
    for _ in range(170):
        x = azar.randrange(6, 812, 7)
        y = altura(x) + 14 + azar.random() ** 1.3 * 130
        luces += (f'<rect x="{x}" y="{y:.0f}" width="{azar.choice([3, 4, 5])}" height="4" '
                  f'fill="{azar.choice([AMARILLO, AMARILLO, ROSA, CIAN])}" opacity="{azar.uniform(.45, 1):.2f}"/>')
    sol = "".join(f'<rect x="{645 - m}" y="{y}" width="{2 * m}" height="{h}" fill="{c}"/>' for y, h, m, c in [
        (40, 12, 30, AMARILLO), (52, 14, 52, AMARILLO), (66, 16, 68, "#FFA46B"), (86, 14, 78, "#FF7A83"),
        (105, 12, 78, ROSA), (123, 10, 72, ROSA), (140, 8, 60, "#D82C9A"), (155, 6, 46, "#B0269A")])
    linea = " ".join(f"{x},{y}" for x, y in cerro)
    return f"""<svg viewBox="0 0 820 290" preserveAspectRatio="xMaxYMax slice" xmlns="http://www.w3.org/2000/svg">
<style>.ojos {{ animation: parpadeo 5s infinite; transform-box: fill-box; transform-origin: center; }}
.cola {{ animation: cola 3.2s ease-in-out infinite alternate; transform-box: fill-box; transform-origin: 0% 100%; }}
@keyframes parpadeo {{ 0%, 94%, 100% {{ transform: scaleY(1); }} 97% {{ transform: scaleY(.1); }} }}
@keyframes cola {{ from {{ transform: rotate(-7deg); }} to {{ transform: rotate(12deg); }} }}
@media (prefers-reduced-motion: reduce) {{ .ojos, .cola {{ animation: none; }} }}</style>
<defs><linearGradient id="cielo" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#160B3D"/>
<stop offset="1" stop-color="#5B1A78"/></linearGradient></defs>
<rect width="820" height="290" fill="url(#cielo)"/>{sol}
<polygon points="0,190 120,120 230,185 350,100 470,170 570,118 700,172 820,80 820,290 0,290" fill="#2B1466"/>
<polygon points="{linea} 820,290 0,290" fill="#110829"/>
<polyline points="{linea}" fill="none" stroke="{CIAN}" stroke-width="2.5"/>{luces}
<g transform="translate(612,98)">
<path class="cola" d="M58 76 Q88 74 84 46 Q82 34 90 28" fill="none" stroke="#0C0722" stroke-width="9" stroke-linecap="round"/>
<path d="M14 80 Q10 48 22 40 L18 10 L31 20 H45 L58 10 L54 40 Q66 50 62 80 Z" fill="#0C0722" stroke="{CIAN}" stroke-width="2" stroke-linejoin="round"/>
<g class="ojos"><rect x="26" y="26" width="7" height="6" fill="{AMARILLO}"/><rect x="43" y="26" width="7" height="6" fill="{AMARILLO}"/></g>
<rect x="24" y="43" width="28" height="4" fill="{ROSA}"/></g></svg>"""


# Como imagen, porque Streamlit quita los SVG escritos dentro de HTML
PAISAJE = "data:image/svg+xml;base64," + base64.b64encode(_paisaje().encode()).decode()


def aplicar():
    st.html(CSS)


def cabecera(corta=False):
    texto = ("Escribe en tu idioma." if corta else
             "Pregunta por tus envíos, devoluciones, pagos, MercaPuntos y garantías. Escribe en tu idioma.")
    st.html(f'<div class="cabecera {"corta" if corta else ""}"><img src="{PAISAJE}" alt="">'
            f'<div class="texto"><h1 class="nombre">MercaAndes</h1><p>{texto}</p></div></div>')


def datos(d, pais):
    """Etiquetas bajo cada respuesta: tema, país y tiempo."""
    tema = d["tema"]                          # viene de una lista fija en rag.py
    st.html(f'<div class="datos"><span class="tema" style="background:{COLOR_TEMA[tema]}">{NOMBRE_TEMA.get(tema, tema)}</span>'
            f'<span>Compra en {pais}</span><span>{d["segundos"]} s</span></div>')
