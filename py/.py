1
a = int(input("Digite o primeiro número: "))
b = int(input("Digite o segundo número: "))
c = int(input("Digite o terceiro número: "))

media = (a + b + c) / 3
print("Média:", media)



2
n1 = float(input("Digite o primeiro número: "))
p1 = float(input("Digite o peso do primeiro número: "))

n2 = float(input("Digite o segundo número: "))
p2 = float(input("Digite o peso do segundo número: "))

n3 = float(input("Digite o terceiro número: "))
p3 = float(input("Digite o peso do terceiro número: "))

media = (n1*p1 + n2*p2 + n3*p3) / (p1 + p2 + p3)
print("Média ponderada:", media)


3
n = int(input("Digite um número: "))
print("Antecessor:", n - 1)
print("Sucessor:", n + 1)


4
a1 = float(input("Digite o primeiro ângulo: "))
a2 = float(input("Digite o segundo ângulo: "))

a3 = 180 - (a1 + a2)
print("Terceiro ângulo:", a3)


5
reais = float(input("Digite o valor em reais: "))
cotacao = float(input("Digite a cotação do dólar: "))

dolares = reais / cotacao
print("Valor em dólares:", dolares)


6
kb = float(input("Digite o valor em KB: "))

bits = kb * 1024 * 8
bytes_ = kb * 1024
mb = kb / 1024
gb = mb / 1024

print("Bits:", bits)
print("Bytes:", bytes_)
print("MB:", mb)
print("GB:", gb)



7
palavra = input("Digite uma palavra: ")
k = int(input("Digite o valor de k: "))

print("Letra:", palavra[k-1])


8
letra = input("Digite uma letra minúscula: ")
print("Maiúscula:", letra.upper())


8
horas = int(input("Horas trabalhadas: "))
valor_hora = float(input("Valor da hora: "))

horas_normais = 160
extras = horas - horas_normais

salario = horas_normais * valor_hora + extras * valor_hora * 1.5
print("Pagamento:", salario)



9 
valor = float(input("Valor do empréstimo: "))

prestacoes = []
prestacoes.append(valor * 0.20)

for i in range(1, 5):
    prestacoes.append(prestacoes[i-1] * 1.07)

total = sum(prestacoes)
juros = total - valor

print("Prestações:", prestacoes)
print("Total pago:", total)
print("Total de juros:", juros)


10
valor = float(input("Valor do empréstimo: "))

prestacoes = []
prestacoes.append(valor * 0.20)

for i in range(1, 5):
    prestacoes.append(prestacoes[i-1] * 1.07)

total = sum(prestacoes)
juros = total - valor

print("Prestações:", prestacoes)
print("Total pago:", total)
print("Total de juros:", juros)


11
preco = float(input("Preço atual do veículo: "))

novo_preco = preco / 1.20  # retirando o IPI
print("Preço promocional:", novo_preco)



12
pedreiros = int(input("Número de pedreiros: "))
ajudantes = int(input("Número de ajudantes: "))
diaria = float(input("Valor da diária do pedreiro: "))

dias = 180
total = (pedreiros * diaria + ajudantes * (diaria / 2)) * dias

print("Gasto total:", total)



13

valor_reais = float(input("Valor da passagem em reais: "))
milhas = float(input("Valor da passagem em milhas: "))

passagem = float(input("Valor da passagem desejada em reais: "))

proporcao = milhas / valor_reais
milhas_necessarias = passagem * proporcao

print("Milhas necessárias:", milhas_necessarias)