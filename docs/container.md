# Container Setup

## Why use a container?

A container packages the application and its dependencies together. This makes the application easier to run consistently on different computers without manually installing all dependencies.

## Base image

The Dockerfile uses `python:3.12-slim` as its base image.

- Python 3.12 provides the Python environment needed by the application.
- The slim version is smaller than the standard Python image, reducing image size.

## Dockerfile steps

The Dockerfile builds the application image step by step:

1. Selects the Python base image.
2. Sets the working directory inside the container.
3. Copies the requirements file into the container.
4. Installs the required Python packages.
5. Copies the application files into the container.
6. Starts the application when the container runs.≈
