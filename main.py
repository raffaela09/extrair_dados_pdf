import streamlit as st
import pdfplumber

st.set_page_config(page_title="teste", layout="wide")

st.title("teste")
st.write("ajuste os numeros abaixo para encontrar a area do texto")

arquivo_pdf = st.file_uploader("Faca o upload", type=["pdf"])

if arquivo_pdf: 
    with pdfplumber.open(arquivo_pdf) as pdf:
        pagina = pdf.pages[0]
        
        st.info(f"dimensoes desta pagina: Largura{pagina.width} x {pagina.height}")
        col1, col2 = st.columns([3,7,])
        
        with col1:
            st.subheader("Area do Cabeçario")
            st.caption("Isole apenas o bloco de titulo e o dado embaixo dele.")
            
            
            cab_x0 = st.number_input("esquerda cabeçalho (X0)", min_value=0.0, value=50.0, step=10.0, key = "c_x0")
            cab_top = st.number_input("topo cabeçalho)", min_value=0.0, value=30.0, step=10.0, key ="c_top")
            x0 = st.number_input("esquerda (X0)", min_value=0.0, value=250.0, step=10.0, key ="c_x1")
            top = st.number_input("topo (y0)", min_value=0.0, value=80.0 , step=10.0, key ="c_bottom")
            
            st.markdown("---")
            
            st.subheader("Area da tabela")
            st.caption("visualize a area onde estao as colunas invisiveis")
            
            tab_x0 = st.number_input("esquerda cabeçalho (X0)", min_value=0.0, value=50.0, step=10.0, key = "t_x0")
            tab_top = st.number_input("topo cabeçalho)", min_value=0.0, value=150.0, step=10.0, key ="t_top")
            tab_x0 = st.number_input("esquerda (X0)", min_value=0.0, value=250.0, step=10.0, key ="t_x1")
            top = st.number_input("topo (y0)", min_value=0.0, value=80.0 , step=10.0, key ="t_bottom")
            
        with col2: 
            st.subheader("Ponto inicial (direita/baixo)")
            x1 = st.number_input("direita (X1)", min_value=0.0, max_value=float(pagina.width), value=200.0, step=10.0)
            bottom = st.number_input("baixo (y1)", min_value=0.0, max_value=float(pagina.height), value=100.0 , step=10.0)
            
        with col3:
            st.subheader("Resultado")
            
            if x1 > x0 and bottom > top:
                try:
                    caixa =(x0, top, x1, bottom)
                    area_recortada = pagina.crop(caixa)
                    
                    texto_extraido = area_recortada.extract_text()
                    
                    if texto_extraido:
                        st.success("Texto encontrado nesta area:")
                        st.code(texto_extraido, language="text")
                    else:
                        st.warning("area vazia, tente aumentar a caixa ou mudar as coordenadas")
                except ValueError as e:
                    st.error("Erro ao recortar. Verifique se as coordenadas estao dentro da paginas")
            else:
                st.error("A direita(x1) tem que ser maior que a esquerda (x0) e a base (y1) maior que o topo (Y0)")