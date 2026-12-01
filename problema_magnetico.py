"""
Problema Circuito Magnético · Método del curso (Máquinas Eléctricas)
Núcleo de dos ventanas: reluctancias, flujos, intensidad de campo H y densidad de flujo B.
Ejecutar:  streamlit run problema_magnetico.py      Requiere: streamlit
"""
import math

import streamlit as st

MU0 = 4 * math.pi * 1e-7


def calcular_nucleo(n=700, i=5.0, mur=4500.0, prof=30.0,
                    a_izq=20.0, v1=30.0, a_cen=18.0, v2=30.0, a_der=22.0,
                    h_sup=16.0, h_vent=50.0, h_inf=20.0):
    """Todas las dimensiones en cm. Longitudes medias sobre la línea central del núcleo."""
    cm = 0.01
    # longitudes medias [m]
    l_vert = (h_vent + h_sup / 2 + h_inf / 2) * cm           # patas verticales
    l_h1 = (a_izq / 2 + v1 + a_cen / 2) * cm                  # tramo horizontal izquierdo
    l_h2 = (a_cen / 2 + v2 + a_der / 2) * cm                  # tramo horizontal derecho
    # áreas [m²]
    A = lambda ancho: ancho * prof * cm ** 2
    k = 1 / (mur * MU0)
    R1 = k * l_vert / A(a_izq)                                 # pata izquierda
    R2 = k * l_h1 / A(h_sup)                                   # superior izquierdo
    R6 = k * l_h1 / A(h_inf)                                   # inferior izquierdo
    R3 = k * l_h2 / A(h_sup)                                   # superior derecho
    R4 = k * l_vert / A(a_der)                                 # pata derecha
    R5 = k * l_h2 / A(h_inf)                                   # inferior derecho
    R7 = k * l_vert / A(a_cen)                                 # pata central
    Rq1 = R1 + R2 + R6
    Rq2 = R3 + R4 + R5
    Rq3 = R7 * Rq2 / (R7 + Rq2)
    Rq4 = Rq1 + Rq3
    fmm = n * i
    phi_t = fmm / Rq4
    phi_x = Rq2 / (R7 + Rq2) * phi_t                           # pata central
    phi_y = R7 / (R7 + Rq2) * phi_t                            # pata derecha
    lcx = 2 * (l_h1 + l_vert)                                  # trayectoria de la ventana izquierda
    lcy = 2 * (l_h1 + l_h2 + l_vert)                           # trayectoria exterior
    return dict(R1=R1, R2=R2, R3=R3, R4=R4, R5=R5, R6=R6, R7=R7, Rq1=Rq1, Rq2=Rq2, Rq3=Rq3,
                Rq4=Rq4, fmm=fmm, phi_t=phi_t, phi_x=phi_x, phi_y=phi_y, lcx=lcx, lcy=lcy,
                hx=fmm / lcx, hy=fmm / lcy, bx=phi_x / A(a_cen), by=phi_y / A(a_der),
                bt=phi_t / A(a_izq))


# ----------------------------------------------------------------------------
# INTERFAZ
# ----------------------------------------------------------------------------
st.set_page_config(page_title="Problema Circuito Magnético", page_icon="🧲", layout="wide",
                   initial_sidebar_state="collapsed")
st.markdown("""
<style>
    .stApp { background: #080039; color: white; }
    .block-container { max-width: 1200px; padding-top: 2rem; padding-bottom: 3rem; }
    h1, h2, h3, p { color: white !important; }
    div[data-testid="stForm"] { background: #D9D9D9; border: 5px solid #464646;
        border-radius: 12px; padding: 1.2rem 1.8rem 1.6rem 1.8rem; }
    div[data-testid="stForm"] label, div[data-testid="stForm"] p,
    div[data-testid="stForm"] span { color: #080039 !important; font-weight: 700 !important; }
    div[data-testid="stForm"] input { background: #F7F7F7 !important;
        color: #080039 !important; font-weight: 700 !important; }
    .plate-heading { color: #080039 !important; text-align: center; font-size: 1.15rem;
        font-weight: 800; letter-spacing: 2px; border-bottom: 3px solid #080039;
        padding-bottom: .5rem; margin: .2rem 0 .8rem 0; }
    div[data-testid="stFormSubmitButton"] > button { background: #D9D9D9;
        color: #080039; border: 2px solid white; border-radius: 8px;
        font-weight: 800; padding: .65rem 2.5rem; display: block; margin: 1rem auto; }
    .result-card { background: #D9D9D9; color: #080039; border-radius: 9px;
        padding: 1rem 1.2rem; margin: .4rem 0; min-height: 75px; }
    .result-name { color: #080039; font-weight: 800; font-size: .95rem; }
    .result-value { color: #080039; font-size: 1.15rem; font-weight: 600; margin-top: .25rem; }
</style>
""", unsafe_allow_html=True)
st.markdown("<h1 style='text-align:center'>🧲 Problema Circuito Magnético</h1>"
            "<p style='text-align:center; color:#D9D9D9 !important;'>Núcleo de dos ventanas · "
            "reluctancias, flujos, H y B · método del curso</p>", unsafe_allow_html=True)

with st.form("datos"):
    st.markdown("<div class='plate-heading'>BOBINA Y MATERIAL</div>", unsafe_allow_html=True)
    c = st.columns(4)
    n = c[0].number_input("N (vueltas)", 1, 100000, 700, 10)
    i = c[1].number_input("Corriente i [A]", 0.01, 1000.0, 5.0, 0.5)
    mur = c[2].number_input("Permeabilidad relativa μr", 1.0, 1e6, 4500.0, 100.0)
    prof = c[3].number_input("Profundidad [cm]", 1.0, 500.0, 30.0, 1.0)
    st.markdown("<div class='plate-heading'>DIMENSIONES DEL NÚCLEO [cm]</div>",
                unsafe_allow_html=True)
    c = st.columns(5)
    a_izq = c[0].number_input("Ancho pata izquierda", 1.0, 500.0, 20.0, 1.0)
    v1 = c[1].number_input("Ancho ventana 1", 1.0, 500.0, 30.0, 1.0)
    a_cen = c[2].number_input("Ancho pata central", 1.0, 500.0, 18.0, 1.0)
    v2 = c[3].number_input("Ancho ventana 2", 1.0, 500.0, 30.0, 1.0)
    a_der = c[4].number_input("Ancho pata derecha", 1.0, 500.0, 22.0, 1.0)
    c = st.columns(3)
    h_sup = c[0].number_input("Espesor superior", 1.0, 500.0, 16.0, 1.0)
    h_vent = c[1].number_input("Alto de las ventanas", 1.0, 500.0, 50.0, 1.0)
    h_inf = c[2].number_input("Espesor inferior", 1.0, 500.0, 20.0, 1.0)
    enviado = st.form_submit_button("CALCULAR")


def tarjetas(items, n=3):
    for k in range(0, len(items), n):
        for col, (nom, val) in zip(st.columns(n), items[k:k + n]):
            col.markdown(f"<div class='result-card'><div class='result-name'>{nom}"
                         f"</div><div class='result-value'>{val}</div></div>",
                         unsafe_allow_html=True)


if enviado:
    try:
        R = calcular_nucleo(n, i, mur, prof, a_izq, v1, a_cen, v2, a_der, h_sup, h_vent, h_inf)
        st.markdown("<h2 style='text-align:center'>RESULTADOS</h2>", unsafe_allow_html=True)
        st.markdown("<h3>Reluctancias [A·v/Wb]</h3>", unsafe_allow_html=True)
        tarjetas([(f"R{k}", f"{R['R' + str(k)]:,.3f}") for k in range(1, 8)] + [
            ("R_q1 = R₁ + R₂ + R₆", f"{R['Rq1']:,.3f}"),
            ("R_q2 = R₃ + R₄ + R₅", f"{R['Rq2']:,.3f}"),
            ("R_q3 = R₇ ∥ R_q2", f"{R['Rq3']:,.3f}"),
            ("R_q4 = R_q1 + R_q3", f"{R['Rq4']:,.3f}"),
            ("Fuerza magnetomotriz N·i", f"{R['fmm']:,.1f} A·v"),
        ])
        st.markdown("<h3>Flujos</h3>", unsafe_allow_html=True)
        tarjetas([("a) φ_T", f"{R['phi_t']:.4f} Wb"),
                  ("b) φ_x (pata central)", f"{R['phi_x']:.4f} Wb"),
                  ("c) φ_y (pata derecha)", f"{R['phi_y']:.4f} Wb")])
        st.markdown("<h3>Intensidad de campo y densidad de flujo</h3>", unsafe_allow_html=True)
        tarjetas([("d) H_x = N·i / l_cx", f"{R['hx']:,.3f} A·v/m"),
                  ("e) H_y = N·i / l_cy", f"{R['hy']:,.3f} A·v/m"),
                  ("Longitudes l_cx / l_cy", f"{R['lcx']:.2f} m / {R['lcy']:.2f} m"),
                  ("f) B_x = φ_x / A₇", f"{R['bx']:.3f} T"),
                  ("g) B_y = φ_y / A₄", f"{R['by']:.3f} T"),
                  ("B en la pata izquierda", f"{R['bt']:.3f} T")])
        if max(R['bx'], R['by'], R['bt']) > 2.0:
            st.warning("Hay valores de B mayores a 2 T. Un núcleo real se saturaría; con μr "
                       "constante el resultado es teórico, como en el método del curso.")
    except (ValueError, ZeroDivisionError) as e:
        st.error(f"No fue posible realizar el cálculo. {e}")
