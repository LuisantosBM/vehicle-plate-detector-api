# ALPR API Service

Sistema de reconocimiento automático de placas vehiculares (ALPR - Automatic License Plate Recognition) desarrollado con FastAPI y modelos de inteligencia artificial.

## Descripción

API REST para la detección y lectura de placas vehiculares a partir de imágenes codificadas en base64. Utiliza técnicas de visión por computadora y OCR para extraer el texto de las placas con un nivel de confianza asociado.

## Características

- Detección automática de placas vehiculares en imágenes
- Extracción de texto mediante OCR
- API REST con autenticación
- Respuesta con nivel de certeza de la predicción
- Dockerizado para fácil despliegue
- CORS configurado para integración con aplicaciones web

## Tecnologías

- **FastAPI**: Framework web moderno y rápido
- **Fast-ALPR**: Biblioteca especializada en reconocimiento de placas
- **OpenCV**: Procesamiento de imágenes
- **ONNX Runtime**: Inferencia del modelo de IA
- **Docker**: Contenedorización de la aplicación
- **Python 3.11**: Lenguaje de programación

## Estructura del Proyecto

```
ReconocimientoPlacas/
├── app/
│   ├── main.py              # Punto de entrada de la aplicación
│   ├── modelIA/
│   │   └── models.py        # Carga y gestión del modelo ALPR
│   ├── modelos/
│   │   └── esquemas.py      # Esquemas Pydantic
│   └── security/
│       └── autenticacion.py # Sistema de autenticación
├── Dockerfile               # Configuración Docker
├── requirements.txt         # Dependencias Python
├── .env                     # Variables de entorno (no incluido en repo)
└── .env.example            # Plantilla de variables de entorno
```

## Requisitos Previos

- Python 3.11 o superior
- Docker (opcional, para despliegue en contenedor)
- Dependencias del sistema para OpenCV

## Instalación

### Instalación Local

1. Clonar el repositorio:
```bash
git clone https://github.com/tu-usuario/alpr-api-service.git
cd alpr-api-service
```

2. Crear un entorno virtual:
```bash
python -m venv venv
source venv/bin/activate  # En Windows: venv\Scripts\activate
```

3. Instalar dependencias:
```bash
pip install -r requirements.txt
```

4. Configurar variables de entorno:
```bash
cp .env.example .env
# Editar .env con tus credenciales
```

5. Ejecutar la aplicación:
```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### Instalación con Docker

1. Construir la imagen:
```bash
docker build -t alpr-api-service .
```

2. Ejecutar el contenedor:
```bash
docker run -d -p 8000:8000 --env-file .env alpr-api-service
```

## Uso

### Endpoint Principal

**POST** `/placa`

Detecta y lee la placa vehicular de una imagen.

#### Headers
```
Authorization: Basic <credenciales>
Content-Type: application/json
```

#### Request Body
```json
{
  "imagen_base64": "base64_encoded_image_string"
}
```

#### Response Exitoso (200)
```json
{
  "status": 200,
  "placa": "ABC1234",
  "certeza": 0.95
}
```

#### Response - No se detectó placa (404)
```json
{
  "error": "No se detectó ninguna placa"
}
```

#### Response - Error en la imagen (400)
```json
{
  "status": 400,
  "message": "No se pudo decodificar la imagen"
}
```

### Ejemplo de Uso

#### Python
```python
import requests
import base64

# Leer y codificar imagen
with open("imagen_vehiculo.jpg", "rb") as image_file:
    encoded_string = base64.b64encode(image_file.read()).decode()

# Realizar petición
url = "http://localhost:8000/placa"
headers = {
    "Content-Type": "application/json"
}
auth = ("api.ia.placas", "tu_password")
data = {
    "imagen_base64": encoded_string
}

response = requests.post(url, json=data, headers=headers, auth=auth)
print(response.json())
```

#### cURL
```bash
curl -X POST "http://localhost:8000/placa" \
  -H "Content-Type: application/json" \
  -u "api.ia.placas:tu_password" \
  -d '{"imagen_base64":"tu_imagen_en_base64"}'
```

## Configuración

### Variables de Entorno

Crear un archivo `.env` basado en `.env.example`:

```env
API_USERNAME=tu_usuario
API_PASSWORD=tu_password_seguro
```

## Documentación de la API

Una vez que la aplicación esté corriendo, puedes acceder a la documentación interactiva en:

- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## Desarrollo

### Ejecutar en modo desarrollo
```bash
uvicorn app.main:app --reload
```

### Ejecutar tests
```bash
pytest
```

## Seguridad

- La API utiliza autenticación básica HTTP
- Las credenciales deben configurarse mediante variables de entorno
- Nunca subir el archivo `.env` al repositorio
- Se recomienda usar HTTPS en producción
- Configurar CORS según las necesidades específicas de tu aplicación

## Contribuciones

Las contribuciones son bienvenidas. Por favor:

1. Fork el proyecto
2. Crea una rama para tu feature (`git checkout -b feature/NuevaCaracteristica`)
3. Commit tus cambios (`git commit -m 'Agregar nueva característica'`)
4. Push a la rama (`git push origin feature/NuevaCaracteristica`)
5. Abre un Pull Request

## Licencia

Este proyecto está bajo la Licencia MIT. Ver el archivo `LICENSE` para más detalles.

## Contacto

Para preguntas o soporte, por favor abre un issue en el repositorio.

## Roadmap

- [ ] Agregar tests unitarios y de integración
- [ ] Implementar rate limiting
- [ ] Soporte para múltiples placas en una imagen
- [ ] API de análisis de historial de detecciones
- [ ] Integración con bases de datos para almacenamiento
- [ ] Webhooks para notificaciones en tiempo real
- [ ] Soporte para diferentes formatos de placas internacionales
