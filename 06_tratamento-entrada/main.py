# declaração de variáveis 
nome = input("Informe seu nome: ").strip().title() # elimina espaço
idade = int(input("Informe sua idade: "))
altura = float(input("Informe sua altura: ").replace(",","."))

# saida de dados
print(f"Nome do usuário {nome}. tipo: {type(nome)}")
print(f"Idade: {idade}. tipo: {type(idade)}")
print(f"Altura: {altura} metros. tipo: {type(altura)}")