# Project api_mosyne

`api_mosyne` is a robust FastAPI-based backend that provides a wide range of AI-powered image editing services. It leverages Runpod Serverless for high-performance inference, AWS S3 for reliable storage, and MongoDB for user and session management.

## 🚀 Key Features

The API offers several advanced image processing capabilities, organized into specialized modules:

- **Image Upscaling**: Enhance image resolution while preserving quality.
- **Remove Anything**: Seamlessly remove objects or people from images.
- **Background Management**:
  - Remove backgrounds from images.
  - Replace backgrounds using text prompts or reference images.
- **Generative Fill**: Intelligently fill or extend parts of an image (inpainting/outpainting).
- **Text-to-Image**: Generate high-fidelity images from text prompts using models like Realistic Vision and Pony.
- **Image Resizing**: Standard utility for adjusting image dimensions.
- **Task Status Tracking**: Monitor the progress of asynchronous AI tasks.

## 🛠 Tech Stack

- **Framework**: [FastAPI](https://fastapi.tiangolo.com/) (Python)
- **Database**: [MongoDB](https://www.mongodb.com/) (via Motor/Pymongo)
- **Cloud Storage**: [AWS S3](https://aws.amazon.com/s3/)
- **AI Computing**: [Runpod Serverless](https://www.runpod.io/serverless)
- **Image Processing**: [Pillow](https://python-pillow.org/), [OpenCV](https://opencv.org/)
- **Configuration**: [Dynaconf](https://www.dynaconf.com/) / TOML

## 📦 Installation & Setup

### Prerequisites

- Python 3.10+
- [Conda](https://docs.conda.io/en/latest/) (recommended)
- Docker (optional, for containerized deployment)
- MongoDB access

### Local Setup (Conda)

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd api_mosyne
   ```

2. **Create and activate environment**:
   ```bash
   conda create -n fastapi_base python=3.10
   conda activate fastapi_base
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Configuration**:
   - Create a `.env` file in the root directory (refer to `.env.example` if available).
   - Ensure `settings.toml` and `.secrets.toml` are correctly configured with your API keys (Runpod, AWS, MongoDB, OpenAI).

5. **Run the application**:
   ```bash
   bash run.sh
   # Or manually:
   cd app
   uvicorn main:app --reload --host 0.0.0.0 --port 7000
   ```

### Deployment (Docker)

To run the system using Docker:

```bash
docker build -t api_mosyne .
docker run -p 8000:8000 --env-file .env api_mosyne
```

## ⚙️ Configuration

The project uses a structured configuration system through `settings.toml` and `.env`.

- **`settings.toml`**: Contains general app settings, Runpod worker URLs, and S3 credentials.
- **`.env`**: Stores local environment variables like `PORT`, `HOST`, and `DEBUG`.
- **`.secrets.toml`**: (Recommended for production) Stores sensitive keys away from version control.

## 📖 API Documentation

Once the server is running, you can access the interactive API documentation (Swagger UI) at:

`http://localhost:7000/docs` (or your configured host/port)

## 🤝 Contribution

Contributions are welcome! Please follow the existing code structure and formatting conventions when submitting a Pull Request.
