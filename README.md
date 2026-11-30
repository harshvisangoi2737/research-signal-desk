# Research Signal Desk

A four-class research paper abstract classification system built using TF-IDF with Logistic Regression, LSTM and fine-tuned two-layer BERT.

## Live Demo

- Streamlit Application:(https://research-signal-desk-98w5qjyer7dfijahqkdsw7.streamlit.app/)
- [Hugging Face Model](https://huggingface.co/harshvisangoi/research-signal-desk-model)

## Data Collection

Research paper abstracts were collected directly through the arXiv API using the Python arxiv package.

- Main dataset (2023): 2,040 abstracts
- Shifted dataset (2025): 220 abstracts
- Total: 2,260 abstracts

The four primary categories are:

- cs.AI — Artificial Intelligence
- cs.LG — Machine Learning
- cs.CV — Computer Vision
- cs.CL — Computation and Language

The dataset was cleaned, deduplicated and split into training, validation and test sets using a fixed random seed. No author metadata was saved.

Data collection code is included in the notebook.

**Sources:**
- https://export.arxiv.org/api/query
- https://info.arxiv.org/help/api/
- https://pypi.org/project/arxiv/

arXiv abstracts retain their original rights. Redistribution permissions should be reviewed before publishing the collected data.

## Models

1. TF-IDF + Logistic Regression
2. Long Short-Term Memory (LSTM)
3. Fine-tuned Tiny BERT

## Results (Macro-F1)

| Model | Validation | Original Test | Shifted Test | Drop |
|---|---:|---:|---:|---:|
| TF-IDF | 0.7400 | 0.7685 | 0.7145 | 0.0541 |
| LSTM | 0.3189 | 0.3691 | 0.3201 | 0.0490 |
| Tiny BERT | 0.5510 | 0.5632 | 0.4307 | 0.1324 |

## Distribution Shift Analysis

TF-IDF achieved the highest macro-F1 score on both the original and shifted test datasets. Tiny BERT experienced the largest performance drop under distribution shift. Changes in research vocabulary and topic distribution between 2023 and 2025 are possible explanations for this decline, although these causes have not been independently established.

## Error Analysis

Ten misclassified examples from the best-performing model are generated and examined in the notebook.

## How to Run

### Training and Evaluation

Open the provided Jupyter notebook in Google Colab, select a CPU or GPU runtime and run all cells required for data collection, training and evaluation.

### Running the Application Locally

Install the dependencies:

`pip install -r requirements.txt`

Launch the application:

`streamlit run app.py`

The application downloads the trained model directly from Hugging Face and displays the top three predicted categories with their confidence scores.

## Deployment

The best-performing TF-IDF model is hosted on Hugging Face Hub. The interactive application is deployed using Streamlit Community Cloud instead of Gradio Spaces due to Hugging Face hosting restrictions, following the alternative suggested in the bootcamp group.
