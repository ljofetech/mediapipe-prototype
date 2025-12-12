# Extra information

## 📌 **1. MediaPipe GitHub Repository**

**URL:** (Google’s official GitHub repo for MediaPipe)

This repository contains the **source code**, **models**, and **example pipelines** for MediaPipe — Google’s framework for building cross-platform multimodal machine-learning pipelines.
It includes solutions like **Hands, Face Mesh, Pose, Object Detection**, and provides sample code for Python, C++, and mobile platforms.

<https://github.com/google-ai-edge/mediapipe/tree/master>

## 📌 **2. MediaPipe Solutions Guide (Official Documentation)**

**URL:** (Google’s official MediaPipe documentation)

This guide explains how to **use MediaPipe Solutions** on different platforms (web, desktop, mobile, embedded devices).
It covers:

* How the frameworks work
* APIs and configuration options
* Tutorials for Hands, Face Mesh, Pose, Image Processing, etc.
* Best practices for real-time ML on edge devices

This is the **main reference** for developers using MediaPipe.

<https://ai.google.dev/edge/mediapipe/solutions/guide>

## 📌 **3. Command: `pip uninstall sounddevice -y`**

This command **automatically uninstalls** the Python package **`sounddevice`** without asking for confirmation (`-y`).
It is useful when:

* Removing audio dependencies
* Fixing conflicts with other libraries
* Cleaning up unused packages

## 📌 **4. Running the ASGI Server with Daphne**

This project uses **Daphne** as the ASGI server to run the application defined in `handapi.asgi:application`.

To start the server, run:

```bash
python -m daphne -p 8000 handapi.asgi:application
```

### What This Command Does

* **python -m daphne**
  Runs Daphne as a Python module.

* **-p 8000**
  Specifies the port number. The server will be available at:
  `http://127.0.0.1:8000/`

* **handapi.asgi:application**
  Points Daphne to the ASGI application instance.

  * `handapi.asgi` → the module containing the ASGI configuration
  * `application` → the ASGI application object that Daphne should serve

### When to Use

Use this command whenever you want to run the ASGI server in a local development environment or in a simple production-like setup without additional process managers.
