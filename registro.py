import time
import pyautogui
import pandas as pd

pyautogui.PAUSE = 0.5 # Garantir que os comandos sejam executados corretamente

# 1. Abrir o Google Chrome no usuário Default
pyautogui.press("win")
pyautogui.write("chrome")
pyautogui.press("enter")

time.sleep(1) # Garante que o navegador abriu

pyautogui.click(624, 622) # Abrir perfil no caso do meu navegador

# 2. Abrir o sistema de registro de produtos
end = "https://dlp.hashtagtreinamentos.com/python/intensivao/login"
pyautogui.write(end)
pyautogui.press("enter")

time.sleep(2) # Garante que o site está carregado

# 3. Fazer login no sistema
pyautogui.press("tab")
pyautogui.write("emailteste@gmail.com")

pyautogui.press("tab")
pyautogui.write("minha_senha")

pyautogui.press("tab")
pyautogui.press("enter")

# 4. Pegar dados dos produtos a serem registrados
dados = pd.read_csv("produtos.csv")

for linha in dados.itertuples(index=False):
    pyautogui.click(670, 365)

    pyautogui.write(str(linha.codigo))
    pyautogui.press("tab")

    pyautogui.write(str(linha.marca))
    pyautogui.press("tab")

    pyautogui.write(str(linha.tipo))
    pyautogui.press("tab")

    pyautogui.write(str(linha.categoria))
    pyautogui.press("tab")

    pyautogui.write(str(linha.preco_unitario))
    pyautogui.press("tab")

    pyautogui.write(str(linha.custo))
    pyautogui.press("tab")

    if not pd.isna(linha.obs):
        pyautogui.write(str(linha.obs))
    pyautogui.press("tab")

    pyautogui.press("enter") # Registra o produto
    pyautogui.scroll(1000) # Volta ao início da página