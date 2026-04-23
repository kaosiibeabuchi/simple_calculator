FROM python:3.12-alpine

# sets the workinhg directory inside the container to /app
WORKDIR /app

#copies the uv and uvx binaries from the uv image to the /bin directory of the current image
COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

# copies the contents of the current directory (where the Dockerfile is located) to the /app directory in the container
COPY . /app

# Using uv sync because this uv version doesn't support --include-all
RUN uv sync

RUN uv run pytest


# sets the default command to run when the container starts
CMD [ "uv", "run", "python", "-m", "calculator.calculator" ]