# 🧥 Classificador de Vestimentas – FastAPI + Keras

Esta é uma aplicação web construída com **FastAPI**, **Jinja2** e um modelo de Machine Learning em **TensorFlow/Keras**.  
O usuário envia uma imagem (foto de Tênis, Calça ou Camiseta) e a aplicação retorna a classificação prevista pelo modelo.

---

## 📦 Instalação

Antes de iniciar, certifique-se de ter o **Python 3.10+** instalado.

1. Clone o repositório:

```bash
git clone https://github.com/malf75/predicao-vestimentas-ml.git
cd predicao-vestimentas-ml
```

2. (Opcional) Crie e ative um ambiente virtual:

```bash
python -m venv .venv
source .venv/bin/activate  # Linux/macOS
.venv\Scripts\activate     # Windows
```

3. Instale as dependências:

```bash
pip install -r requirements.txt
```

4. Execute o servidor FastAPI com:

```bash
uvicorn main:app --reload
```

5. Acesse a aplicação no seu servidor local.
