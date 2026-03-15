#biblioteca = pacote de dados



import pyautogui
import time

# pyautogui.click --- > clicar
# pyautogui.write --- > escrever um texto
# pyautogui.press ----> apertar uma tecla
# pyautogui.hotkey ---->apertar um atalho (hotkey)
# Pyautogui.PAUSE ----> espaço de tempo entra cada comando(segundo)   
pyautogui.PAUSE = 0.5
link = "https://dlp.hashtagtreinamentos.com/python/intensivao/login"
# passo a passo do programa (lógica de programação)
# passo 1: Entrar no sistema da empresa 
# abrir navegador
pyautogui.press('win')
pyautogui.write('chrome')
pyautogui.press('enter')


pyautogui.write(link)
pyautogui.press('enter')
# fazer uma pausa maior para o site carregar
time.sleep(3)
#espera 3 segundos antes do próximo comando

# passo 2: fazer login
#clicar no campo de email
pyautogui.click(x=1097, y=617)
pyautogui.write( 'lourencogus0@gmail.com')
pyautogui.press('tab')
pyautogui.write('Sua_senha_maravilhosamente-segura')
pyautogui.press('tab')
pyautogui.press('enter')
# fazer uma pausa maior para o site carregar
time.sleep(3)

# passo 3: abrir base de dados (importar dados)
#pip install pandas openpyxl
import pandas 
tabela = pandas.read_csv('produtos.csv')
print(tabela )

#para cada linha dentro da tabela (indetação-executar várias vezes para cada linha da tabela margem)
for linha in tabela.index:
    #se fosse para ler as colunas: for colunas tabela.columns
    # passo 4: cadastrar um produto

    pyautogui.click(x=869, y=445)

    #código
    codigo= str(tabela.loc[linha, 'codigo'])
    pyautogui.write(codigo)
    pyautogui.press('tab')

    #marca
    marca=str(tabela.loc[linha, 'marca'])
    pyautogui.write(marca)
    
    pyautogui.press('tab')

    #tipo
    tipo = str(tabela.loc[linha, 'tipo']) 
    pyautogui.write(tipo)
    pyautogui.press('tab')

    #categoria
    categoria = str(tabela.loc[linha, 'categoria'])
    pyautogui.write(categoria)
    pyautogui.press('tab')

    #preço
    preco = str(tabela.loc[linha, 'preco_unitario'])
    pyautogui.write(preco)
    pyautogui.press('tab')

    #custo
    custo=str(tabela.loc[linha, 'custo'])
    pyautogui.write(custo)
    pyautogui.press('tab')

    #obs
    obs=str(tabela.loc[linha, 'obs'])
    if obs != 'nan': 
        pyautogui.write(obs)
    pyautogui.press('tab')

    pyautogui.press('enter')
    #voltar para o inicio da tela
    pyautogui.scroll(5000)

   
#scroll 5000 pixels ultrapassa a tela e leva o cursor pro topo


#string = str é texto
#NaN = not a number
# !=  --> isso significa diferente
# passo 5: repetir o passo 4 até acabar lista de produtos


 
