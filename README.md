# Research Signal Desk
Four-class arXiv abstract classification using TF-IDF, LSTM and fine-tuned two-layer BERT.

## Data
Collected directly via https://export.arxiv.org/api/query using https://pypi.org/project/arxiv/ . API documentation: https://info.arxiv.org/help/api/ . Primary categories: cs.AI, cs.LG, cs.CV, cs.CL. Main 2023: 2040; shifted 2025: 220. No author metadata saved. arXiv abstracts retain their original rights; review redistribution permissions before publishing data. The collection code is in the notebook.

## Results (macro-F1)
| Model     |   validation |   original |   shifted |   Drop |
|:----------|-------------:|-----------:|----------:|-------:|
| TF-IDF    |       0.74   |     0.7685 |    0.7145 | 0.0541 |
| LSTM      |       0.3189 |     0.3691 |    0.3201 | 0.049  |
| Tiny BERT |       0.551  |     0.5632 |    0.4307 | 0.1324 |

Best validation model: TF-IDF. Largest original-to-shift drop: Tiny BERT (0.1324). Changes in research vocabulary and topic mix across years are possible explanations, not proven causes. Review the error examples for evidence.

## Run
Open the notebook in Colab, select CPU or GPU and Run all. For deployment, upload the selected model files to a Hugging Face model repo and the space folder to a Gradio Space; set MODEL_REPO to the model repo ID.

## Deployment Update
The live demo uses Streamlit Community Cloud instead of Gradio Spaces due to Hugging Face hosting restrictions.

Model: https://huggingface.co/harshvisangoi/research-signal-desk-model
