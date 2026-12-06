# Product Review Sentiment Analyzer

Two ways to classify product reviews and turn them into insights. The first compares pre-trained transformer models (DistilBERT and multilingual BERT). The second is an LLM web app (ILMU or Gemini) that explains each sentiment and summarises the overall product feedback.

Natural Language Processing (NLP) group project.

**Tech stack:** Python, Hugging Face Transformers & Datasets, scikit-learn, Seaborn, ipywidgets, ILMU API, Gemini API, HTML/CSS/JavaScript

## 1. Transformer Models (`bert_sentiment_analyzer.ipynb`)
- **DistilBERT** (fine-tuned on SST-2) predicts positive or negative.
- **Multilingual BERT** predicts 1–5 stars, which are mapped back to positive or negative.
- Tested on [Amazon Polarity](https://huggingface.co/datasets/fancyzhx/amazon_polarity) reviews, with accuracy, confusion matrices and confidence comparison.
- Includes an interactive widget to test both models on your own reviews.

**Finding:** DistilBERT gives higher confidence because it is binary. BERT spreads its probability across 5 star ratings.

![BERT results](bert_results.png)

**Run:** open in Google Colab and add a Hugging Face token as a Colab secret named `HF_TOKEN`.

## 2. LLM Web App (`llm_sentiment_analyzer.py`)
- Paste up to 20 reviews to get each review's sentiment (positive, negative, neutral or mixed), confidence and a one-line reason, plus overall product insights.
- Prompt engineering forces strict JSON output, which the backend parses.
- Supports ILMU models (`ilmu-nemo-nano`, `nemo-super`), chosen for better Malay and mixed-language understanding, and `gemini-2.5-flash`.
- Exports results to CSV or JSON.
- Uses only the Python standard library, so there is nothing to install.

![LLM web app](llm_app.png)

**Run:**
```bash
python llm_sentiment_analyzer.py
```
It opens at http://localhost:8080. Enter your ILMU or Gemini API key in the page.
