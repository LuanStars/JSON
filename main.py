import json

ARQUIVO_CADASTROS = "cadstros.json"

def exibir_menu():
    print("\========== MENU ==========")
    print("1 - Cadastrar pessoa"),
    print("2 - Ver cadastros")
    print("3 - Sair")
    print("----------------")

def salvar_cadastros (cadastros):
    with open(ARQUIVO_CADASTROS, "w", encoding="utf-8") as arquivo:
              json.dump(cadastros, arquivo, indent=4, ensure_ascii=False)

def carregar_cadastro():
      try:
            with open(ARQUIVO_CADASTROS, "r", encoding="utr-8") as arquivo:
                  return json.load(arquivo)
      except (FileNotFoundError, json.JSONDecoderError):
            return[]
      
def cadastrar_pessoa(cadastros):
      nome = input("Nome: ")
      idade = input("Idade ")
      turma = input("Turma ")
      curso= input("Curso ")
cadastros.append({"Nome" : nome, "Idade": idade, "Turma": turma, "Curso": curso})
salvar_cadastros(cadastros)
print("Cadastro realizado om sucesso!")

def ver_cadastros(cadastros)
if not cadsatros:
     print("\nNenhum cadastro realizado.")
else:
     print("\n----------LISTA DE CADASTROS ==========")
     for i, pessoa in enumerate(cadastros, 1):
          print(f"{i}. Nome: {pessoa['Nome']}, Idade:{pessoa['Idade']}, Turma: {pessoa})
                
def


