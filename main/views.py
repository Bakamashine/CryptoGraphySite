from django.shortcuts import render, redirect
from django.http import HttpRequest
from main.form import SevenLabFormEncryptor, InputFieldLower, SevenLabFormDecryptor
from main.service import EncryptDecryptVigenereView
from django.views import View
from django.http import HttpResponse



def index(req: HttpRequest):
    return render(req, "main/index.html")


def SevenLabIndex(req: HttpRequest):
    return render(req, "main/7lab.html", {"form_encrypt": SevenLabFormEncryptor, "form_decrypt": SevenLabFormDecryptor})

def SevenLabEncrypt(req: HttpRequest):
    return EncryptDecryptVigenereView(req, True, SevenLabFormEncryptor)

def SevenLabDecrypt(req: HttpRequest):
    return EncryptDecryptVigenereView(req, False, SevenLabFormDecryptor)
