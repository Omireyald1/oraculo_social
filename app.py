import streamlit as st
# Importamos la función y las variables de nuestro archivo lógico
from logic import consultar_oraculo, visto, tarda_responder, publica_historias, respuestas_cortas, inicia_conversacion, busca_contacto_fisico, menciona_amigos, dice_estar_ocupado

st.set_page_config(page_title="El Oráculo Social", page_icon="🔮")

st.title("🔮 El Oráculo Social")
st.markdown("""
Bienvenido al Oráculo. Selecciona las señales que has observado en esa persona 
y el sistema inferirá sus intenciones ocultas basándose en la lógica proposicional.
""")

st.divider()

st.subheader("Paso 1: ¿Qué has observado?")

# Usamos columnas para que se vea ordenado
col1, col2 = st.columns(2)

hechos_activos = []

with col1:
    st.write("**Señales Digitales**")
    if st.checkbox("Me dejó en visto"):
        hechos_activos.append(visto)
    if st.checkbox("Tarda más de una hora en responder"):
        hechos_activos.append(tarda_responder)
    if st.checkbox("Da respuestas muy cortas (ok, jaja)"):
        hechos_activos.append(respuestas_cortas)
    if st.checkbox("Publica historias (IG/WA)"):
        hechos_activos.append(publica_historias)
    if st.checkbox("Me dice que está muy ocupado/a"):
        hechos_activos.append(dice_estar_ocupado)

with col2:
    st.write("**Señales Directas**")
    if st.checkbox("Inicia la conversación a veces"):
        hechos_activos.append(inicia_conversacion)
    if st.checkbox("Busca contacto físico (toca el brazo, etc.)"):
        hechos_activos.append(busca_contacto_fisico)
    if st.checkbox("Menciona a otros amigos o prospectos"):
        hechos_activos.append(menciona_amigos)

st.divider()

# Botón de acción
if st.button("🔮 Consultar al Oráculo", type="primary"):
    
    st.subheader("Paso 2: Resultados de la Inferencia")
    
    if not hechos_activos:
        st.warning("⚠️ Necesitas seleccionar al menos una señal para que el Oráculo funcione.")
    else:
        # Llamamos a nuestra función matemática
        resultados = consultar_oraculo(hechos_activos)
        
        # Mostramos los resultados con colores dependiendo del veredicto
        for estado, veredicto in resultados.items():
            if veredicto == "Confirmado":
                st.success(f"**{estado.upper()}**: {veredicto} ✅")
            elif veredicto == "Descartado":
                st.error(f"**{estado.upper()}**: {veredicto} ❌")
            else:
                st.info(f"**{estado.upper()}**: {veredicto} 🤷‍♂️ (Faltan datos)")