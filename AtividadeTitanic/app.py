import streamlit as st
import joblib
import pandas as pd

modelo = joblib.load('modelo.pkl')

st.title(" Previsão de Sobrevivência - Titanic")
st.write("Preencha os dados do passageiro para descobrir se ele sobreviveria ao naufrágio!")

st.divider() 

col1, col2 = st.columns(2)

with col1:
    pclass = st.selectbox("Classe do Navio (Pclass)", [1, 2, 3], help="1 = Primeira Classe, 3 = Terceira Classe")
    sexo = st.radio("Sexo", ["Masculino", "Feminino"])
    idade = st.number_input("Idade", min_value=0, max_value=100, value=30)

with col2:
    sibsp = st.number_input("Número de irmãos/cônjuges a bordo", min_value=0, max_value=10, value=0)
    fare = st.number_input("Tarifa paga (Fare em £)", min_value=0.0, max_value=600.0, value=32.0)

sex_val = 0 if sexo == "Masculino" else 1

st.divider()

if st.button(" Fazer Previsão", use_container_width=True):

    dados_usuario = pd.DataFrame([[pclass, sex_val, idade, sibsp, fare]], 
                                 columns=['Pclass', 'Sex', 'Age', 'SibSp', 'Fare'])
    

    previsao = modelo.predict(dados_usuario)[0]
    

    if previsao == 1:
        st.success(" O passageiro **SOBREVIVERIA** ao Titanic!")
        st.balloons() 
    else:
        st.error(" O passageiro **NÃO SOBREVIVERIA**.")
        st.snow()