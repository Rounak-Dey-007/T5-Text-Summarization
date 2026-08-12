# Text Summarization using T5

A web-based abstractive text summarization project built using a fine-tuned **T5-small Transformer**. The project takes user-provided text as input and generates a concise summary through a FastAPI backend and a simple HTML/CSS/JavaScript frontend.

## Project Overview

This project fine-tunes the pretrained `t5-small` encoder-decoder Transformer on a dialogue-to-summary dataset.

The overall workflow is:

```text
Dataset
   ↓
Data Analysis
   ↓
Data Cleaning / Preprocessing
   ↓
T5 Tokenization
   ↓
Dialogue → Input IDs
Summary  → Target Labels
   ↓
T5-small Fine-tuning
   ↓
Trained Model + Tokenizer
   ↓
Inference
   ↓
FastAPI Backend
   ↓
HTML + CSS + JavaScript Frontend
   ↓
Generated Summary
```

## Features

- Text preprocessing and cleaning
- T5 tokenizer for converting text to token IDs
- Fine-tuning of pretrained `t5-small`
- Dialogue-to-summary sequence-to-sequence learning
- GPU-based training in Google Colab
- Saved fine-tuned model and tokenizer
- Text summarization inference
- FastAPI backend
- HTML/CSS/JavaScript frontend
- Local web application for testing

## Dataset

The project uses a dialogue-to-summary dataset with:

- `dialogue` — input text
- `summary` — target summary

The full dataset is **not included in this repository**. Obtain the dataset separately and place the required files in the location expected by the training notebook.

If you are reproducing the training process, update the dataset paths in the notebook according to your local environment.

## Model

The project uses:

```text
Model: T5-small
Architecture: Encoder-Decoder Transformer
Task: Abstractive Text Summarization
```

The pretrained T5 model is fine-tuned on the project dataset rather than trained from scratch.

## Training

Training was performed in Google Colab using GPU acceleration.

The training pipeline includes:

1. Loading the dataset.
2. Inspecting shape, data types, missing values, and dataset information.
3. Removing invalid/null records.
4. Cleaning the text using regular expressions.
5. Preparing dialogue and summary text.
6. Tokenizing the dialogue as the input sequence.
7. Tokenizing the summary as the target sequence.
8. Assigning target token IDs to the `labels` field.
9. Fine-tuning `T5ForConditionalGeneration`.
10. Saving model checkpoints.
11. Saving the trained model and tokenizer for inference.

The cleaned training notebook is available under:

```text
notebooks/Text_Summarizer_Clean.ipynb
```

## Inference Pipeline

For a new user input:

```text
User Text
   ↓
Text Cleaning
   ↓
T5 Tokenizer
   ↓
Input IDs + Attention Mask
   ↓
Fine-tuned T5 Model
   ↓
Generated Token IDs
   ↓
Tokenizer Decode
   ↓
Summary Text
```

## Web Application

The application uses:

- **Frontend:** HTML, CSS, JavaScript
- **Backend:** FastAPI
- **Model:** Fine-tuned T5-small
- **Inference:** Hugging Face Transformers

The frontend sends the user's text to the FastAPI backend. The backend loads/uses the fine-tuned T5 model and tokenizer, generates the summary, and returns the result to the webpage.

## Suggested Project Structure

```text
Text-Summarization/
│
├── app/
│   ├── main.py
│   ├── summarizer.py
│   └── preprocessing.py
│
├── static/
│   ├── style.css
│   └── script.js
│
├── templates/
│   └── index.html
│
├── notebooks/
│   └── Text_Summarizer_Clean.ipynb
│
├── model/
│   └── README.md
│
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation

Clone the repository:

```bash
git clone <https://github.com/Rounak-Dey-007/T5-Text-Summarization.git>
cd Text-Summarization
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

Activate it on Linux/macOS:

```bash
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Running the Application

After placing the application files and configuring the model path:

```bash
uvicorn app.main:app --reload
```

The FastAPI application will normally be available at:

```text
http://127.0.0.1:8000
```

Open the address in a browser to use the web application.

## Fine-Tuned Model

The fine-tuned T5-small model is **not included in this GitHub repository** because the model weights are larger than GitHub's standard file-size limit.

The trained model contains:

```text
config.json
generation_config.json
model.safetensors
tokenizer.json
tokenizer_config.json
```

The application should load the model from the configured model location.

## Important Notes

- The training notebook is intended for training/experimentation.
- The web application uses the already fine-tuned model for inference.
- The complete training dataset is not committed to this repository.
- Model weights may be hosted separately if they are too large for a normal Git repository.
- Do not commit secrets, API keys, virtual environments, cache files, or local machine-specific paths.

## Future Improvements

- Add ROUGE-based evaluation.
- Add a dedicated validation dataset during training.
- Improve repetition control during generation.
- Add input length validation.
- Add better API error handling.
- Add model configuration through environment/config files.
- Deploy the API and frontend to a cloud platform.

## Author

**Rounak**

This project was developed as an end-to-end NLP/Transformer project covering model fine-tuning, inference, backend integration, and frontend development.
