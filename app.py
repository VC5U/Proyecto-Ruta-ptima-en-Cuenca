import streamlit as st
import folium
import pandas as pd
from streamlit_folium import st_folium
from grafo import CUENCA_NODES, pathfinder

st.set_page_config(page_title="Ruta Óptima en Cuenca con A*", layout="wide")
st.title("Ruta Óptima en Cuenca con A*")

# Inicializar session_state
if "ruta" not in st.session_state:
    st.session_state.ruta = []
if "distancia" not in st.session_state:
    st.session_state.distancia = 0
if "explorados" not in st.session_state:
    st.session_state.explorados = 0

# --- SIDEBAR ---
with st.sidebar:
    st.header("Configuración de Ruta")
    origen = st.selectbox("Seleccione el punto de inicio:", list(CUENCA_NODES.keys()))
    destino = st.selectbox("Seleccione el punto de destino:", list(CUENCA_NODES.keys()))
    
    # Opciones adicionales si quieres agregar
    st.checkbox("Evitar peajes", key="evitar_peajes")
    st.checkbox("Ruta más rápida", key="ruta_rapida")
    
    # Botón de cálculo
    st.button("Calcular Ruta", on_click=lambda: calcular_ruta())

    st.markdown("---")
    st.subheader("Guía Práctica")
    st.markdown("""
    1. Seleccione origen y destino.  
    2. Marque las opciones adicionales según prefiera.  
    3. Presione 'Calcular Ruta' para ver resultados.  
    4. Revise la tabla y mapa interactivo.
    """)

# --- FUNCIONES ---
def calcular_ruta():
    if origen == destino:
        st.warning("El origen y destino no pueden ser iguales.")
        return
    ruta, distancia_total, nodos_explorados = pathfinder.find_path(origen, destino)
    if ruta is None:
        st.error("No se encontró ninguna ruta entre los puntos seleccionados.")
    else:
        st.session_state.ruta = ruta
        st.session_state.distancia = distancia_total
        st.session_state.explorados = nodos_explorados

# --- MAIN AREA ---
if st.session_state.ruta:
    ruta_str = " -> ".join(st.session_state.ruta)
    st.success(f"Ruta encontrada: {ruta_str}")
    st.info(f"Distancia total aproximada: {st.session_state.distancia:.2f} km")
    st.info(f"Nodos explorados: {st.session_state.explorados}")

    # Tabla de pasos de la ruta
    pasos = []
    dist_acumulada = 0
    for i, nodo in enumerate(st.session_state.ruta):
        n = CUENCA_NODES[nodo]
        dist_parcial = 0 if i == 0 else 1  # Aquí puedes calcular la distancia real entre nodos
        dist_acumulada += dist_parcial
        pasos.append({
            "Paso": i+1,
            "Lugar": nodo,
            "Lat": n["lat"],
            "Lon": n["lon"],
            "Distancia Parcial": dist_parcial,
            "Distancia Acumulada": dist_acumulada
        })
    df = pd.DataFrame(pasos)
    st.subheader("Detalles de la Ruta")
    st.dataframe(df)

    # Botón de descarga CSV
    csv = df.to_csv(index=False).encode("utf-8")
    st.download_button("Descargar CSV", data=csv, file_name="ruta_cuenca.csv", mime="text/csv")

    # --- MAPA ---
    lat_centro = sum([CUENCA_NODES[n]["lat"] for n in CUENCA_NODES]) / len(CUENCA_NODES)
    lon_centro = sum([CUENCA_NODES[n]["lon"] for n in CUENCA_NODES]) / len(CUENCA_NODES)
    mapa = folium.Map(location=[lat_centro, lon_centro], zoom_start=14)

    coords_ruta = []
    for nodo in st.session_state.ruta:
        n = CUENCA_NODES[nodo]
        coords_ruta.append((n["lat"], n["lon"]))
        folium.CircleMarker(
            [n["lat"], n["lon"]],
            radius=5,
            color="blue",
            fill=True,
            fill_color="blue",
            popup=nodo
        ).add_to(mapa)

    folium.PolyLine(coords_ruta, color="blue", weight=4, opacity=0.7).add_to(mapa)
    folium.Marker([CUENCA_NODES[st.session_state.ruta[0]]["lat"], CUENCA_NODES[st.session_state.ruta[0]]["lon"]],
                  popup=f"Inicio: {st.session_state.ruta[0]}", icon=folium.Icon(color="green")).add_to(mapa)
    folium.Marker([CUENCA_NODES[st.session_state.ruta[-1]]["lat"], CUENCA_NODES[st.session_state.ruta[-1]]["lon"]],
                  popup=f"Destino: {st.session_state.ruta[-1]}", icon=folium.Icon(color="red")).add_to(mapa)

    st.subheader("Visualización de la Ruta")
    st_folium(mapa, width=700, height=500)
