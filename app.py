from fastapi import FastAPI, Request   # FastAPI => build backend application, Request => handles requests between client & server
from pydantic import BaseModel         # pydantic => Data validation using Python type hints, here string is correct data
from transformers import T5Tokenizer, T5ForConditionalGeneration
import torch
import re                              # regex => Uses to clean input data
from fastapi.templating import Jinja2Templates # Jinja2Templates => Uses to represent the UI to the backend
from fastapi.responses import HTMLResponse     # HTMLResponse => Uses to response back as valid HTML file
from fastapi.staticfiles import StaticFiles    # StaticFiles => Uses to response back as a single file


# Initialize FastAPI app
app = FastAPI(title="Text Summerizer", description="Text Summerization using T5 model", version="1.01")
app.mount("/static", StaticFiles(directory="."), name="static")

# Load saved Model and Tokenizer
model = T5ForConditionalGeneration.from_pretrained("./best_results")
tokenizer = T5Tokenizer.from_pretrained("./best_results")

# Set the device
if torch.cuda.is_available():
    device = torch.device("cuda")
elif torch.backends.mps.is_available():
    device = torch.device("mps")
else:
    device = torch.device("cpu")

model.to(device)

# Set the requesting templets(html, css, js)
templets = Jinja2Templates(directory=".")        # "." means curr folder

# Set the validation data formate
class DataInput(BaseModel):
    dialogue: str

# Clean the Requesting data
def replace_pattern(text):
  text = re.sub(r"\r\n|\r|\n", " ", text)      # Extra Lines
  text = re.sub(r"\s+", " ", text)       # Extra Space
  text = re.sub(r"<.*?>", " ", text)     # Every type of tags
  text = text.strip().lower()

  return text

# Pass the condition for summerization
def summerize_text(dialogue : str) -> str:      # Dialogue type will be a string and the output also be a string
  # Clean the Textual Data 
  dialogue = replace_pattern(dialogue)
  # Tokenize that data
  dialogue_token = tokenizer(
      dialogue,
      padding='max_length',
      max_length=512,
      truncation=True,
      return_tensors='pt'
    )
  # Summerize the tokenize data
  token_summery = model.generate(
      input_ids=dialogue_token['input_ids'].to(device),
      attention_mask=dialogue_token['attention_mask'].to(device),
      max_new_tokens=200,
      num_beams=4,               #Beam search would find out optimal label out of generated 4 labels
      no_repeat_ngram_size=3,    #Not produce the same 3-token sequence repeatedly
      repetition_penalty=1.1,    #Stop the model from repeatedly selecting tokens it has already generated
      early_stopping=True
  )
  # Convert to Summerize Textual Data
  summery = tokenizer.decode(
      token_summery[0],         #Convert via input_ids
      skip_special_tokens=True  #Tags
  )

  return summery

# Define API Endpoints(GET & SET)
@app.post("/text_summery")
async def summerize(dialogue: DataInput):
   summery = summerize_text(dialogue.dialogue)
   return {"summery": summery}

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
   return templets.TemplateResponse(
    request=request,
    name="index.html"
   )