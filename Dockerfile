FROM python:3.10-slim

# RUN sudo apt install curl
# RUN curl -LsSf https://astral.sh/uv/install.sh | sh

RUN mkdir -p /requirements
COPY requirements/base.txt /requirements/base.txt

COPY requirements/dev.txt /requirements/dev.txt

RUN pip install -r /requirements/base.txt
RUN pip install -r /requirements/dev.txt
COPY settings.toml settings.toml
COPY app /app
WORKDIR /app
RUN mkdir -p alembic
RUN pip install opencv-python opencv-python-headless opencv-contrib-python-headless 
RUN pip install numpy==1.26.4
EXPOSE 8000
CMD uvicorn main:app --reload --host 0.0.0.0 --port 8000