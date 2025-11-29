from fastapi import FastAPI, Request, File, UploadFile
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from tensorflow.keras.preprocessing.image import img_to_array
from keras.layers import TFSMLayer
from PIL import Image
import numpy as np

app = FastAPI()

templates = Jinja2Templates(directory="templates")

model = TFSMLayer("model.savedmodel", call_endpoint="serving_default")

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.post("/predict", response_class=HTMLResponse)
async def predict(request: Request, file: UploadFile = File(...)):

    image = Image.open(file.file).convert("RGB")
    image = image.resize((224, 224))
    image = img_to_array(image)
    image = np.expand_dims(image, axis=0) / 255.0

    output = model(image)
    prediction = output['sequential_3'].numpy()
    class_idx = np.argmax(prediction)

    classes = ["Tênis", "Calça", "Camiseta"]
    label = classes[class_idx]

    return templates.TemplateResponse("index.html", {
        "request": request,
        "result": label
    })