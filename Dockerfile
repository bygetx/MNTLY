# FROM amd64/python:3.11.4
# COPY . /app
# WORKDIR /app


# RUN pip install -U pip
# RUN pip install --upgrade setuptools
# RUN pip install -r requirements.txt

# EXPOSE 8080


# CMD python application.py
FROM amd64/python:3.11.4

# Set environment variables
ENV VIRTUAL_ENV=/opt/venv
ENV PATH="$VIRTUAL_ENV/bin:$PATH"

# Create the virtual environment
RUN python -m venv $VIRTUAL_ENV

# Make sure pip is upgraded
RUN $VIRTUAL_ENV/bin/python -m pip install --upgrade pip

# Set the working directory in the container
WORKDIR /app

# Copy the current directory contents into the container at /app
COPY . /app

# Install required packages
RUN $VIRTUAL_ENV/bin/python -m pip install -r requirements.txt

# Expose the port
EXPOSE 8080

# Set the command to run the application
CMD $VIRTUAL_ENV/bin/python application.py