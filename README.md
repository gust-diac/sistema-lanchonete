# SISTEMA DE GERENCIAMENTO DE PRODUTOS E PEDIDOS DE UMA LANCHONETE
------------------------------------------------------------------------------------------------------------------------------------


Programa em Python, executado no terminal, para gerenciar produtos, colaboradores e pedidos de uma lanchonete. 
Possui dois perfis (ADM e COLABORADOR), cada um com acesso apenas às suas funções. 
Os dados ficam em arquivos de texto (.txt), separados por ponto e vírgula, e são recuperados quando o programa é aberto novamente.

------------------------------------------------------------------------------------------------------------------------------------
# 1) ARQUIVOS NO REPOSITÓRIO:
------------------------------------------------------------------------------------------------------------------------------------
- lanchonete.py   Arquivo principal do programa
- txt_adm.txt     Usuários ( login;senha;perfil )
- txt_prod.txt    Produtos ( código;descrição;preço )
- txt_ped.txt     Pedidos registrados
- README.txt  	  Este arquivo

------------------------------------------------------------------------------------------------------------------------------------
# 2) COMO EXECUTAR:
------------------------------------------------------------------------------------------------------------------------------------
1) Coloque o arquivo lanchonete.py e os arquivos .txt na MESMA pasta.
2) Abra o terminal nessa pasta.
3) Execute:   python lanchonete.py
   (em alguns computadores o comando é: python3 lanchonete.py, ou só execute com a extensão CODE RUNNER)

Os arquivos txt_prod.txt e txt_ped.txt são criados automaticamente caso
não existam. O arquivo txt_adm.txt precisa conter ao menos o
administrador inicial (veja o item 5).

------------------------------------------------------------------------------------------------------------------------------------
# 3) CREDENCIAIS INICIAIS DO ADMINISTRADOR E COLABORADOR
------------------------------------------------------------------------------------------------------------------------------------
ADMINISTRADOR:
Login:  admin
Senha:  1234
Perfil: ADM

COLABORADOR
Login: teste
Senha:1234
Perfil: COLABORADOR

--------------------------------------------------------------------------------------------------------------------------------
# 4) FUNCIONALIDADES
--------------------------------------------------------------------------------------------------------------------------------

Menu inicial: 1 - Realizar login / 0 - Encerrar programa

Administrador (ADM):
- Cadastrar produto (código único, descrição e preço positivo)
- Consultar produtos (consulta geral ou por código)
- Alterar produto (descrição, preço ou ambos; com confirmação)
- Excluir produto (com confirmação)
- Cadastrar colaborador (login único; perfil sempre COLABORADOR)

Colaborador:
- Consultar produtos (cardápio)
- Gerar pedido (vários itens e quantidades; calcula subtotais e total;
  grava em txt_ped.txt com número único, preservando a descrição e o
  preço praticados na hora da venda)

Validações: campos vazios, uso de ";" nos campos, opções inexistentes
nos menus, códigos e logins duplicados, produto não encontrado, preço
inválido e quantidade não positiva. As validações são feitas antes das
conversões numéricas, sem try/except.


--------------------------------------------------------------------------------------------------------------------------------
# 5) RECURSOS UTILIZADOS
--------------------------------------------------------------------------------------------------------------------------------

Somente o que o enunciado do projeto que fiz na faculdade permitia: tipos básicos, if/elif/else, while,
for, listas, funções (def), strings (strip, split, isdigit, replace,
lower, startswith, endswith, count), input/print e arquivos com
open()/close(), readlines() e writelines(). Não foram usados
try/except, with, compreensão de listas, lambda, classes, bibliotecas
externas ou interface gráfica.




--------------------------------------------------------------------------------------------------------------------------------
# 6) DECLARAÇÃO DE USO DE INTELIGÊNCIA ARTIFICIAL
--------------------------------------------------------------------------------------------------------------------------------

Ferramenta: ChatGPT.

Finalidade: perguntar algumas funções que eram fora de meu conhecimento e principalmente entender melhor manipulação de arquivos e lógica.
