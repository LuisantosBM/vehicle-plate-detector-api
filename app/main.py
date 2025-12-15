from fastapi import FastAPI, Depends
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
import base64
import cv2
import numpy as np
import uvicorn

from app.modelIA.models import *
from app.modelos.esquemas import *
from app.security.autenticacion import *

app = FastAPI()

# Middleware CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # O ajusta a ["http://localhost:3000"] si prefieres restringir
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Iniciando modelo
alpr_model = model_get_placas()

@app.post("/placa")
def detectar_placa(data: ImagenBase64, user: str = Depends(authenticate)):
    try:
        # Decodifica la imagen base64
        img_data = base64.b64decode(data.imagen_base64)
        np_arr = np.frombuffer(img_data, np.uint8)
        frame = cv2.imdecode(np_arr, cv2.IMREAD_COLOR)

        if frame is None:
            return {"status":400, "message":"No se pudo decodificar la imagen"}

        # Predicción
        annotated_text = alpr_model.predict(frame)

        if not annotated_text:
            return JSONResponse(status_code=404, content={"error": "No se detectó ninguna placa"})

        placa=annotated_text[0].ocr.text
        certeza=annotated_text[0].ocr.confidence
        
        return {"status":200, "placa": placa, "certeza":certeza}

    except Exception as e:
        return JSONResponse(status_code=500, content={"error": str(e)})

def main():
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)

if __name__ == "__main__":
    main()