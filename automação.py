import pyautogui
import time
import pandas as pd
import openpyxl

pyautogui.PAUSE = 0.5
#tempo de pausa a cada comando

#pyautogui.click = clicar
#pyautogui.write = escrever
#pyautogui.press = aperta uma tecla
#pyautogui.hotkley = aperta um atalho


link = "https://dlp.hashtagtreinamentos.com/python/intensivao/login"

#passo 6.50: entrar no sistema

pyautogui.press("win")
pyautogui.write("chrome")
pyautogui.press("enter")
pyautogui.write(link)
pyautogui.press("enter")
#fazer pausa pro site carregar
time.sleep(3)


#fazer login
pyautogui.click(x=823, y=412)
pyautogui.write("ml9827705@gmail.com")
pyautogui.press("tab") #passar para a senha
pyautogui.write("senha1234")
pyautogui.press("tab")#passar para o botao
pyautogui.press("enter")
time.sleep(4)

#abrir a base de dados

tabela = pd.read_csv("produtos.csv")
print(tabela)
#repetir o processo para todas as linhas da tabela
for linha in tabela.index:
    #cadastrar
    pyautogui.click(x=595, y=293) #formulario
    #codigo
    codigo=str(tabela.loc[linha,"codigo"])#localizar a informação na tabela
    pyautogui.write(codigo)
    pyautogui.press("tab") #proximo campo
    #marca
    marca = str(tabela.loc[linha,"marca"])#localizar a informação na tabela
    pyautogui.write(marca)
    pyautogui.press("tab") #proximo campo
    #tipo
    tipo = (tabela.loc[linha,"tipo"])#localizar a informação na tabela
    pyautogui.write(tipo)
    pyautogui.press("tab") #proximo campo
    #categoria
    categoria = str(tabela.loc[linha,"categoria"])#localizar a informação na tabela
    pyautogui.write(categoria)
    pyautogui.press("tab") #proximo campo
    #preço unitario
    preco_unitario = str(tabela.loc[linha,"preco_unitario"])#localizar a informação na tabela
    pyautogui.write(preco_unitario)
    pyautogui.press("tab") #proximo campo
    #custo
    custo = str(tabela.loc[linha,"custo"])#localizar a informação na tabela
    pyautogui.write(custo)
    pyautogui.press("tab") #proximo campo
    #obs
    obs = str(tabela.loc[linha,"obs"])
    if obs != "nan":
        pyautogui.write(obs)
    pyautogui.press("tab") #proximo campo
    pyautogui.press("enter")

    #voltar para o inicio com  o scroll
    pyautogui.scroll(7000)












