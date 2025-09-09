import streamlit as st
import funcoes


st.image('https://i.pinimg.com/originals/f0/ae/8b/f0ae8bc86ab9b5459880ea9e8894774d.gif')
st.title(' OLA EGOISTAS 😎')
st.subheader('criado com streamlit 😶‍🌫️')

st.markdown("""
# Ame sua familia😶‍🌫️\n
*Quem leu isso é gay😉*\n
""")
st.title("Calculadora imc 📈")

peso = st.number_input("digite seu peso",min_value=0.0)

altura= st.number_input("digite sua altura",min_value=0.0)

btn_calcular = st.button("calcular")

if btn_calcular:
    imc = funcoes.calcular_imc (peso, altura)
    st.success(imc)