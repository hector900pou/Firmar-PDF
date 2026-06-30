import streamlit as st
import fitz  # PyMuPDF
import io

# Configuración del diseño de la página
st.set_page_config(page_title="Firmador de PDFs", page_icon="📝", layout="centered")

st.title("📝 Insertar Firma en PDF")
st.write("Sube tu PDF y tu firma para estamparla automáticamente abajo a la derecha de todas las páginas.")

# 1. Zona de carga de archivos
uploaded_pdf = st.file_uploader("1. Sube tu archivo PDF", type=["pdf"])
uploaded_img = st.file_uploader("2. Sube la imagen de la firma", type=["png", "jpg", "jpeg"])

# 2. Configuración lateral (opcional pero muy útil)
st.sidebar.header("Ajustes de la firma")
ancho_firma = st.sidebar.slider("Ancho (píxeles)", 50, 300, 100)
alto_firma = st.sidebar.slider("Alto (píxeles)", 20, 150, 50)
margen = st.sidebar.slider("Margen desde el borde", 5, 100, 20)

# 3. Procesamiento
if uploaded_pdf and uploaded_img:
    if st.button("Procesar y Firmar PDF"):
        with st.spinner("Procesando el documento..."):
            try:
                # Leer los archivos en memoria para que no necesite guardarlos en el disco duro
                pdf_bytes = uploaded_pdf.read()
                img_bytes = uploaded_img.read()
                
                doc = fitz.open(stream=pdf_bytes, filetype="pdf")
                
                for page in doc:
                    rect_pagina = page.rect
                    ancho_pag = rect_pagina.width
                    alto_pag = rect_pagina.height
                    
                    # Calcular coordenadas
                    x1 = ancho_pag - margen - ancho_firma
                    y1 = alto_pag - margen - alto_firma
                    x2 = ancho_pag - margen
                    y2 = alto_pag - margen
                    
                    rect_destino = fitz.Rect(x1, y1, x2, y2)
                    page.insert_image(rect_destino, stream=img_bytes)
                
                # Guardar el resultado en un buffer de memoria
                output_buffer = io.BytesIO()
                doc.save(output_buffer)
                doc.close()
                output_buffer.seek(0)
                
                st.success("¡PDF firmado con éxito!")
                
                # Botón de descarga web
                st.download_button(
                    label="📥 Descargar PDF Firmado",
                    data=output_buffer,
                    file_name=f"firmado_{uploaded_pdf.name}",
                    mime="application/pdf"
                )
            except Exception as e:
                st.error(f"Ocurrió un error: {e}")
