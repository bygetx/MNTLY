FROM amd64/python:3.11.4
COPY . /app
WORKDIR /app


RUN pip install -U pip
RUN pip install --upgrade setuptools
RUN pip install -r requirements.txt

EXPOSE 8080


CMD python application.py