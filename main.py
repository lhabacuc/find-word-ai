#!/bin/python3
# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    main.py                                            :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: lhabacuc <42skillar@gmail.com>             +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2025/09/19 00:14:07 by lhabacuc          #+#    #+#              #
#    Updated: 2025/09/19 01:10:10 by lhabacuc         ###   ########.fr        #
#                                                                              #
# **************************************************************************** #

import sys
from os.path import isfile

# função para contar ocorrencias
def conte_all_ocorrencias(texto):
	texto1 = texto.lowe()
	palavras = texto1.split()
	contagem = {}
	for palavra in palavras:
		if palavra in contagem:
			contagem[palavra] += 1
		else:
			contagem[palavra] = 1
	return contagem

# função trasformar todo dicionario em minúsculas
def ingnore_case_dict(dicionario):
	return {palavra.lower(): contagem for palavra, contagem in dicionario.items()}

# funçao para remover pontos.
def remuve_pontuacao_dict(dicionario):
	import string
	tabela = str.maketrans('', '', string.punctuation)
	return {palavra.translate(tabela): contagem for palavra, contagem in dicionario.items()}

# função para sub spacoes no dicionario
def sup_spaces_dict(dicionario):
	return {palavra.strip(): contagem for palavra, contagem in dicionario.items()}

# função para ignorar palafvras
def stop_words_dict(dicionario, stop_words):
	return {palavra: contagem for palavra, contagem in dicionario.items() if palavra not in stop_words}

# splitar a string
def string_to_list(texto):
	return texto.split()

# imprime e ordena.
def print_ordemada(dicionario, ordem='c', stop_words=None):
	dic_new1 = ingnore_case_dict(dicionario)
	dic_new2 = remuve_pontuacao_dict(dic_new1)
	if stop_words is not None:
		dic_new2 = stop_words_dict(dic_new2, stop_words)
	dic_new = sup_spaces_dict(dic_new2)
	itens = list(dic_new.items())
	if ordem == 'c':
		itens.sort(key=lambda x: x[1])
	elif ordem == 'd':
		itens.sort(key=lambda x: x[1], reverse=True)
		cont = 1
		for palavra, contagem in itens:
			print(f"{cont} palavra {palavra}: {contagem}")
			cont += 1      

#inicio do programa.
def main():
	if len(sys.argv) == 1 or len(sys.argv) > 3:
		print("Uso: python main.py <texto> <stop_word (opcional)>")
		sys.exit(1)
	texto = ""
	if isfile(sys.argv[1]):
		with open(sys.argv[1], 'r') as file:
			texto = file.read()
	else:
		try:
			texto = sys.argv[1]
		except IndexError:
			print("(texto emply) Uso: python main.py <texto>  <stop_word (opcional)>")
	if texto == "--help" or texto == "-h":
		print("Uso: python main.py <texto> <stop_word (opcional)>")
		print("Onde <texto> pode ser uma string ou o caminho para um arquivo de texto.")
		print("Onde <stop_word (opcional)> pode ser uma string com palavras a serem ignoradas")
		print("O programa conta as ocorrências de cada palavra no texto e exibe o resultado em ordem decrescente.")
		sys.exit(0)
	lista = conte_all_ocorrencias(texto)
	if len(sys.argv) == 3:
		stop_words = string_to_list(sys.argv[2])
		print_ordemada(lista, 'd', stop_words)
	else:
		print_ordemada(lista, 'd')

if __name__ == "__main__":
	main()

