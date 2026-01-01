# Neural Style Transfer Web Application

This application applies artistic style transfer to user-uploaded images using a pre-trained neural network served by TensorFlow Serving, a Flask backend, and a React frontend.

## Prerequisites

- **Docker** and **Docker Compose** installed.
- **Python 3.8+** (for downloading the model).

## Setup Instructions

### 1. Download the Styles Transfer Model
We need to download the pre-trained model and save it in a format compatible with TensorFlow Serving.

1. Create a virtual environment (optional but recommended):
   ```bash
   python -m venv venv
   # Windows
   .\venv\Scripts\activate
   # Linux/Mac
   source venv/bin/activate
   ```

2. Install dependencies:
   ```bash
   pip install tensorflow tensorflow-hub
   ```
   *Note: This requires a significant download (TensorFlow). Please be patient.*

3. Run the download script:
   ```bash
   python backend/scripts/download_model.py
   ```
   This will save the model to `backend/models/style_transfer/1`.

### 2. Run the Application
Start the services using Docker Compose:

```bash
docker-compose up --build
```

This will start:
- **TensorFlow Serving** at `localhost:8501`
- **Backend (Flask)** at `localhost:5000`
- **Frontend (Vite/React)** at `localhost:5173`

### 3. Usage
1. Open your browser to [http://localhost:5173](http://localhost:5173).
2. Upload a **Content Image** (the photo you want to style).
3. Upload a **Style Image** (the artwork/pattern to reference).
4. Click **Apply Style**.
5. View and download the result!

## Troubleshooting

- **Model not found**: Ensure `backend/models/style_transfer/1` contains `saved_model.pb` and `variables`.
- **Backend Connection Error**: Ensure the backend container is running and port 5000 is available.
- **TensorFlow Serving Error**: Check the container logs `docker-compose logs tf-serving`.

## Architecture
- **Frontend**: React (Vite) with modern aesthetic CSS.
- **Backend**: Python Flask app that preprocesses images and communicates with TF Serving.
- **Model Server**: TensorFlow Serving running Google Magenta's Arbitrary Image Stylization model.
