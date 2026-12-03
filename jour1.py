import os

with open("input.txt", "r", encoding="utf-8") as fichier:
    contenu = [int(ligne.strip()) for ligne in fichier]#fichier.read()
dic = {}
#On va faire le compte de chaque elément du texte et les classer
for el in contenu:
    print(el)
    if el in dic:
        dic[el] += 1
    else:
        dic[el] = 1
resultat = sorted(dic.items(), key=lambda x: x[1], reverse=True)
print(resultat)