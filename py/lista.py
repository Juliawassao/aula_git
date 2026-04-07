carrinho= []
print(carrinho)

for i in range (1, 4):
    produto = input ('digite o nome do produto:')
# appen-> adicione o item no final
carrinho.append(produto)

print (carrinho)

#pop -> remove o ultimo item 
carrinho.pop()
print(carrinho)
 
 
indice_arroz= carrinho.index('arroz')