import subprocess

import requests
import yaml


def load_job(text):
    return yaml.load(text)


def resize(filename):
    subprocess.run("convert " + filename + " -resize 400x400 out.jpg", shell=True)


def report(order_id):
    requests.post("https://api.demo-shop.invalid/orders", json={"id": order_id}, verify=False)
