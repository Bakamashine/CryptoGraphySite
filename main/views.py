from django.http import HttpRequest
from django.shortcuts import render

from main.form import SevenLabFormEncryptor, SevenLabFormDecryptor
from main.service import encrypt_decrypt_vigenere_view


def index(req: HttpRequest):
    return render(req, "main/index.html")


def seven_lab_index(req: HttpRequest):
    return render(req, "main/7lab.html", {"form_encrypt": SevenLabFormEncryptor, "form_decrypt": SevenLabFormDecryptor})


def seven_lab_encrypt(req: HttpRequest):
    return encrypt_decrypt_vigenere_view(req, True, SevenLabFormEncryptor)


def seven_lab_decrypt(req: HttpRequest):
    return encrypt_decrypt_vigenere_view(req, False, SevenLabFormDecryptor)
