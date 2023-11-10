FROM python:3.11-slim

ENV VIRTUAL_ENV=/opt/venv
ENV PATH="$VIRTUAL_ENV/bin:$PATH"

WORKDIR /app
RUN python -m venv $VIRTUAL_ENV

RUN $VIRTUAL_ENV/bin/python -m pip install --upgrade pip

COPY . .

RUN $VIRTUAL_ENV/bin/python -m pip install -r requirements.txt
RUN sudo apt-get install lightgbm
EXPOSE 8501

#CMD $VIRTUAL_ENV/bin/python application.py
HEALTHCHECK CMD curl --fail http://localhost:8501/_stcore/health

ENTRYPOINT ["streamlit", "run", "streamlit_app.py", "--server.port=8501", "--server.address=0.0.0.0"]

