# Text Summarization NLP Project

An end-to-end NLP project for automatic text summarization using Pegasus model.

## Features

- Data Ingestion: Download and extract the Samsum dataset
- Data Validation: Validate required files exist
- Data Transformation: Tokenize data using Pegasus tokenizer
- Model Trainer: Fine-tune Pegasus model for summarization
- Model Evaluation: Evaluate using ROUGE metrics
- FastAPI Integration: REST API for predictions

## Installation

```bash
pip install -r requirements.txt
```

## Usage

```bash
python main.py
```

## API

```bash
uvicorn app:app --reload
```
