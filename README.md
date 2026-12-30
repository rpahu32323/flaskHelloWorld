# flaskHelloWorld
A minimal Hello World application built with Flask.

## Setup

Open the project in its dev container. It automatically installs the package in editable mode:

```bash
python -m pip install --upgrade --editable .
```

## Run

Start the app with the console script:

```bash
flask-hello-world
```

Or run the package module:

```bash
python -m flask_hello_world.app
```

Open http://localhost:5000.

## Debug

Open **Run and Debug** in VS Code and select **Python: Flask Hello World**, then press F5. Flask debug mode is enabled for this configuration, and port 5000 is forwarded from the dev container.