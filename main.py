# https://www.tiktok.com/@plnacional_/video/7676218963205819656?q=bolsonaro&t=1792603634517

from selenium import webdriver
from selenium.webdriver.common.by import By
import os
import random
from time import sleep
from selenium.webdriver.common.keys import Keys
import json

# abrir o video no tiktok
def abrir_video(url):
    driver = webdriver.Chrome()
    driver.get(url)
    return driver

# extrai o id do video
def extrair_id_video(url):
    parte1 = url.split("/video/")
    parte2 = parte1[1].split("?")
    id_video = parte2[0]
    return id_video

# extrai n likes, shares e saves
def extrai_likes_shares_saves(driver):
    likes = driver.find_element(By.XPATH, "//strong[@data-e2e='like-count']").text.strip()
    shares = driver.find_element(By.XPATH, "//strong[@data-e2e='share-count']").text.strip()
    saves = driver.find_element(By.XPATH, "//strong[@data-e2e='favorite-count']").text.strip()
    return likes, shares, saves

# scrollar a aba de comentarios para carregar novos e repetir
def scroll_comentarios(driver):
    print("Começando a rolagem automatica dos comentarios")

    primeiro_comentario = driver.find_element(By.XPATH, "//span[@style='color: var(--ui-text-1); font-size: 15px; font-weight: 478;']")
    primeiro_comentario.click()

    for j in range(10):
        driver.switch_to.active_element.send_keys(Keys.PAGE_DOWN)  # envia pg down pro elemento "ativo" encontrado anteriormente (primeiro_comentario)
        print(f"Rolagem {j + 1}/10 feita.")
        sleep(random.randint(1, 10))

# coletar e salva os comentarios
def coleta(driver):
    comentarios = driver.find_elements(By.XPATH, "//span[@style='color: var(--ui-text-1); font-size: 15px; font-weight: 478;']")

    lista_comentarios = []
    for i in range(len(comentarios)):
        texto = comentarios[i].text.strip()  # o .strip() "limpa" o comentario retirando espaços vazios antes e depois do comentario
        if texto:  # para se tiver linhas vazias não salvar
            lista_comentarios.append(texto)

    return lista_comentarios

# define o main do programa
def main():
    url = input("URL do video: ")
    driver = abrir_video(url)

    # abrir o painel de comentarios e fazer o captcha
    input("Abra a aba de comentários e pressione ENTER no terminal")

    scroll_comentarios(driver)

    # coleta as informações necessárias
    id_video = extrair_id_video(url)
    likes, shares, saves = extrai_likes_shares_saves(driver)
    comentarios = coleta(driver)

    # monta o dicionario do json com os elementos coletados do video
    video = {
        "id_video": id_video,
        "url": driver.current_url,
        "likes": likes,
        "compartilhamentos": shares,
        "salvos": saves,
        "comentarios": comentarios
    }

    #salva o dicionario em um arquivo json
    nome_arquivo = f"video_{id_video}.json"
    with open(nome_arquivo, "w", encoding="utf-8") as arquivo:
        json.dump(video, arquivo, ensure_ascii=False, indent=4)
    input("Pressione ENTER para fechar o tiktok")

main()
