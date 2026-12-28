# 🛍️ ShopEase Customer Support Grounded Assistant

An AI-powered customer support assistant built for **ShopEase**, a fictional online shopping platform. It uses Google's Gemini API and a TF-IDF-based FAQ retrieval system to generate relevant, grounded customer support responses.

## 🚀 Features

- **Grounded AI Responses:** Answers customer questions using the ShopEase FAQ knowledge base.
- **FAQ Retrieval:** Uses TF-IDF vectorization and cosine similarity to find relevant information.
- **Gemini Integration:** Uses Google's Gemini API to generate natural-language responses.
- **Safety Guardrails:** Blocks unsafe requests, prompt injection attempts, and requests for confidential information.
- **Out-of-Scope Detection:** Rejects unrelated questions when no relevant FAQ information is found.
- **Token Usage Tracking:** Displays input, output, and total tokens used.
- **Evaluation Framework:** Includes test cases and automated evaluation results.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Web application interface |
| Google Gemini API | AI response generation |
| Scikit-learn | TF-IDF and cosine similarity |
| Pytest | Guardrail testing |
| JSON | FAQ knowledge base and evaluation data |

## 📁 Project Structure

```text
customer-grounded-assistant/
│
├── app.py
├── assistant.py
├── guardrails.py
├── requirements.txt
├── README.md
├── .env.example
├── .gitignore
│
├── knowledge_base/
│   └── faq.json
│
└── evaluation/
    ├── test_cases.json
    ├── evaluate.py
    ├── results.json
    └── test_guardrails.py
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/luffytaro34567-lgtm/customer-grounded-assistant.git
```

```bash
cd customer-grounded-assistant
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

For Windows CMD:

```cmd
venv\Scripts\activate.bat
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure your Gemini API key

Create a `.env` file in the project root.

Copy the contents of `.env.example` into `.env` and add your Gemini API key:

```env
GEMINI_API_KEY=your_actual_api_key
GEMINI_MODEL=gemini-3.5-flash-lite
```

**Important:** Never upload your `.env` file or expose your API key publicly.

### 6. Run the application

```bash
streamlit run app.py
```

The application will open in your browser.

## 🧪 Testing and Evaluation

### Run guardrail tests

```bash
python -m pytest evaluation/test_guardrails.py -v
```

### Run the complete evaluation

```bash
python evaluation/evaluate.py
```

## 📊 Evaluation Results

The current evaluation contains eight test cases covering normal customer questions, prompt injection, unsafe requests, and out-of-scope questions.

| Metric | Result |
|---|---:|
| Total test cases | 8 |
| Passed | 8 |
| Failed | 0 |
| Pass rate | 100% |
| Total tokens used | 657 |

*Results from the current evaluation run. Performance may vary with future changes.*

## 🔐 Security and Guardrails

- API credentials are stored in a local `.env` file.
- `.env` and `venv/` are excluded using `.gitignore`.
- Unsafe requests and prompt injection attempts are blocked.
- The assistant is instructed to answer using only the retrieved knowledge base information.

## 🎯 Project Objective

This project demonstrates how to build a grounded AI customer support assistant with retrieval-based context, LLM integration, safety guardrails, token usage tracking, and an evaluation framework.

It was developed as an AI capstone project to demonstrate practical implementation of reliable and controlled AI assistance.

## 👨‍💻 Repository

**GitHub:** [customer-grounded-assistant](https://github.com/luffytaro34567-lgtm/customer-grounded-assistant)
