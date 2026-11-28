import os
import subprocess
from datetime import datetime


def obtener_usuario():
    return os.getenv("USER")


def obtener_host():
    return subprocess.run(
        ["hostname"],
        capture_output=True,
        text=True
    ).stdout.strip()


def obtener_ip():
    return subprocess.run(
        ["hostname", "-I"],
        capture_output=True,
        text=True
    ).stdout.strip()


def obtener_fecha():
    return datetime.now()


def obtener_memoria():
    return subprocess.run(
        ["free", "-h"],
        capture_output=True,
        text=True
    ).stdout
