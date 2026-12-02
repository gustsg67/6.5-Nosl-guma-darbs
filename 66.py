import csv
import json
import random

def saglaba_punktus(vards, punkti):
    with open("66_highscore.csv", "a", encoding="utf-8", newline="") as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow([vards, punkti])

def paradi_top():
    with open("66_highscore.csv", "r", encoding="utf-8") as csvfile:
        reader = csv.reader(csvfile)
        top = sorted(reader, key=lambda x: int(x[1]), reverse=True)[:5]
        print("Top 5 spēlētāji:")
        for rinda in top:
            print(rinda[0], "-", rinda[1], "punkti")

def ielade_jautajumus():
    with open("66-jautajumi.json", "r") as jautajumi:
        return json.load(jautajumi)
ielade_jautajumus()

def spele_quiz(teksts, vards):
    punkti = 0
    jautajums = random.sample(teksts, 5)
    for jaut in jautajums:
        print(jaut["teksts"])
        print(jaut["varianti"])
        atbilde = int(input("Ievadi kadu no dotajiem variantiem: "))
        if atbilde == jaut["pareizais"]:
            print("Pareizi!")
            punkti += 1
        else:
            print("Nepareizi! Pareizā atbilde ir:", jaut["pareizais"])
    print(vards, "ir ieguvis", punkti, "punkti!")
    saglaba_punktus(vards, punkti)
    paradi_top()


spele_quiz(ielade_jautajumus(), input("Ievadi savu vārdu: "));

