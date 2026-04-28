# 🤖 Machine Learning — Portfólio de Projetos

> Repositório dedicado ao estudo e aplicação prática de **Machine Learning**, cobrindo o ciclo completo de desenvolvimento de modelos: desde o pré-processamento dos dados até a entrega de uma interface interativa para o usuário final.

---

## 📌 Sobre o Repositório

Este repositório reúne projetos desenvolvidos ao longo da disciplina de **Data Science / Machine Learning**, com foco em boas práticas de ciência de dados, clareza de código e reprodutibilidade dos experimentos.

Cada projeto é organizado em seu próprio diretório, contendo:
- Dataset(s) utilizados
- Script de treinamento do modelo
- Modelo serializado (quando aplicável)
- Aplicação ou interface de demonstração
- `requirements.txt` com as dependências isoladas

---

## 🗂️ Projetos

### 🚢 [AtividadeTitanic](./AtividadeTitanic)

**Objetivo:** Prever se um passageiro do Titanic sobreviveria ao naufrágio com base em suas características.

| Item | Detalhe |
|------|---------|
| **Algoritmo** | Random Forest Classifier |
| **Framework de UI** | Streamlit |
| **Dataset** | Titanic — Kaggle (`train.csv`) |
| **Features utilizadas** | `Pclass`, `Sex`, `Age`, `SibSp`, `Fare` |
| **Target** | `Survived` (0 = Não sobreviveu · 1 = Sobreviveu) |
| **Persistência do modelo** | `modelo.pkl` via Joblib |

**Decisões técnicas:**
- **Encoding manual de variável categórica:** a coluna `Sex` é convertida diretamente via `.map({'male': 0, 'female': 1})`, mantendo a solução simples e legível sem depender de `LabelEncoder` ou `OneHotEncoder` para uma variável binária.
- **Imputação pela mediana:** valores nulos em `Age` são preenchidos com a mediana da coluna — estratégia robusta a outliers, preferida em relação à média para dados com distribuições assimétricas.
- **Random Forest com `random_state=42`:** garante reprodutibilidade total do treinamento, permitindo que qualquer colaborador regenere o `modelo.pkl` idêntico ao incluído no repositório.
- **Separação de responsabilidades:** `train.py` cuida exclusivamente do treinamento e da persistência; `app.py` cuida exclusivamente da interface, respeitando o princípio da responsabilidade única.
- **Interface em duas colunas (Streamlit):** layout em `col1 / col2` melhora a usabilidade e evita formulários longos e verticais.
- **Feedback visual imediato:** uso de `st.balloons()` (sobreviveu) e `st.snow()` (não sobreviveu) torna a experiência do usuário mais engajante.

**Como executar:**
```bash
cd AtividadeTitanic
pip install -r requirements.txt
# Opcional: regenerar o modelo
python train.py
# Iniciar a aplicação
streamlit run app.py
```

---

## 🛠️ Stack Tecnológica

| Tecnologia | Finalidade |
|-----------|-----------|
| **Python 3.9+** | Linguagem principal |
| **Pandas** | Manipulação e pré-processamento de dados |
| **Scikit-Learn** | Algoritmos de Machine Learning |
| **Joblib** | Serialização/desserialização de modelos |
| **Streamlit ≥ 1.31** | Interfaces web interativas |
| **NumPy** | Operações numéricas de suporte |

---

## 📐 Princípios Adotados

- **Reprodutibilidade:** seeds fixas (`random_state=42`) e modelos versionados em `.pkl` garantem que qualquer pessoa possa reproduzir os resultados.
- **Separação de preocupações:** scripts de treino e de inferência são mantidos separados para facilitar manutenção e escalabilidade.
- **Simplicidade consciente:** preferência por soluções diretas e legíveis sem over-engineering — adequado ao estágio acadêmico/exploratório do repositório.
- **Dependências isoladas por projeto:** cada subprojeto possui seu próprio `requirements.txt`, evitando conflitos de versões entre experimentos distintos.

---

## 🚀 Como Clonar e Rodar

```bash
# Clone o repositório
git clone https://github.com/T4yson/Machine_Learning.git
cd Machine_Learning

# Acesse o projeto desejado e siga as instruções do seu README
cd AtividadeTitanic
pip install -r requirements.txt
streamlit run app.py
```

---

## 👤 Autor

<table>
  <tr>
    <td align="center">
      <a href="https://github.com/T4yson">
        <img src="https://github.com/T4yson.png" width="100px;" alt="T4yson"/><br/>
        <sub><b>T4yson</b></sub>
      </a>
    </td>
  </tr>
</table>

[![GitHub](https://img.shields.io/badge/GitHub-T4yson-181717?style=flat&logo=github)](https://github.com/T4yson)

---

<p align="center">
  Feito com 💙 e muito Python.
</p>
