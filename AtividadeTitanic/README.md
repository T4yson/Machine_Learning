# 🚢 Previsão de Sobrevivência — Titanic

Aplicação de Machine Learning desenvolvida com **Streamlit** e **Random Forest** para prever se um passageiro do Titanic teria sobrevivido ao naufrágio.

---

## 🎯 Sobre o Projeto

Este projeto faz parte da disciplina de **Data Science** e demonstra o ciclo completo de um modelo de ML de classificação:

- Pré-processamento do dataset Titanic (Kaggle)
- Treinamento de modelo com Random Forest (Classificação)
- Salvamento do modelo em `.pkl` com Joblib
- Interface interativa com Streamlit para previsões em tempo real

---

## 📁 Estrutura de Arquivos

```
AtividadeTitanic/
├── train.py       # Pré-processamento, treino e salvamento do modelo
├── modelo.pkl     # Modelo treinado (gerado pelo train.py)
├── train.csv      # Dataset do Titanic (Kaggle)
├── app.py         # Aplicação Streamlit
└── requirements.txt
```

---

## ⚙️ Como Executar

### 1. Instale as dependências

```bash
pip install -r requirements.txt
```

### 2. Treine o modelo (opcional — já incluído no repositório)

```bash
python train.py
```

### 3. Rode a aplicação

```bash
streamlit run app.py
```

---

## 🧠 Modelo Utilizado

- **Algoritmo:** Random Forest Classifier
- **Features:** Pclass, Sex, Age, SibSp, Fare
- **Target:** Survived (0 = Não sobreviveu, 1 = Sobreviveu)
- **Pré-processamento:** Encoding de sexo (male→0, female→1) e preenchimento de idades nulas com a mediana

---

## 🛠️ Tecnologias

- Python 3.9+
- Streamlit
- Scikit-Learn
- Joblib
- Pandas
