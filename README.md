# ShopEase Customer Support Grounded Assistant

An AI-powered customer support assistant for a fictional online shopping platform called ShopEase.

## Features

- Answers customer questions using a predefined FAQ knowledge base.
- Uses TF-IDF and cosine similarity for FAQ retrieval.
- Uses Google's Gemini API to generate grounded responses.
- Includes guardrails against unsafe requests, prompt injection, and confidential information requests.
- Rejects unrelated questions when no relevant FAQ is found.
- Displays token usage for generated responses.
- Includes an evaluation suite with 8 test cases.

## Technology Stack

- Python
- Streamlit
- Google Gemini API
- Scikit-learn
- TF-IDF
- Pytest

## Project Structure

```text
customer-grounded-assistant/
├── app.py
├── assistant.py
├── guardrails.py
├── requirements.txt
├── .env.example
├── .gitignore
├── knowledge_base/
│   └── faq.json
└── evaluation/
    ├── test_cases.json
    ├── evaluate.py
    ├── results.json
    └── test_guardrails.py
```

## Setup Instructions

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd customer-grounded-assistant
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the environment

Windows CMD:

```cmd
venv\Scripts\activate.bat
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure the API key

Create a `.env` file in the project root using `.env.example` as a template.

Add your Gemini API key and model name.

### 6. Run the application

```bash
streamlit run app.py
```

## Run Tests

Run the guardrail tests:

```bash
python -m pytest evaluation/test_guardrails.py -v
```

Run the full evaluation:

```bash
python evaluation/evaluate.py
```

## Evaluation Results

- Total test cases: 8
- Passed: 8
- Failed: 0
- Pass rate: 100%
- Total tokens used: 657

## Security

- API keys are stored in `.env`.
- `.env` and virtual environment files are excluded from Git.
- The assistant uses guardrails to reject unsafe and prompt-injection requests.

## Project Purpose

This project demonstrates grounded AI responses, FAQ retrieval, basic safety guardrails, token usage tracking, and evaluation for a customer support application.