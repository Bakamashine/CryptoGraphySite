from django.shortcuts import render, redirect
from django.http import HttpRequest
from main.form import SevenLabFormEncryptor, InputFieldLower
from django.http import HttpResponse


russianList = list("абвгдежзийклмнопрстуфхцчшщьыъэюя")
MESSAGE_RUS = "Please, use russian language for a key and your sentence"

def encryptDecryptVigenere(mod: bool, message: list[str], key: str):
    """
    If the parameter 'mod' is true, the current func will return the encrypted sentence
    but, else the parameter 'mod' is false, it will return the decrypted sentence
    """
    final = []
    count = 0
    for index, symbol in enumerate(message):
        final_table = []
        temp_list = []
        temp1 = russianList.index(symbol)
        temp2 = russianList.index(key[count])
        for n in range(len(russianList)):
            if n >= temp2:
                final_table.append(russianList[n])
            else:
                temp_list.append(russianList[n])
        for n in temp_list:
            final_table.append(n)
        if mod:
            final.append(final_table[temp1])
        else:
            temp3 = final_table.index(symbol)
            final.append(russianList[temp3])
        count = (count + 1) % len(key)
    return final

def EncryptDecryptVigenereView(req: HttpRequest, mod: bool, form):
    form = form(req.POST)
    if form.is_valid():
        text = form.cleaned_data['text']
        key = form.cleaned_data['key']
        try:
            chipher = "".join(encryptDecryptVigenere(mod, list(text), key))
            return HttpResponse(f"Answer: {chipher} ")
        except ValueError:
            return HttpResponse(MESSAGE_RUS)        
