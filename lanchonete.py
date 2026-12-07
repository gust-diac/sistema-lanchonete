# Sistema de gerenciamento de produtos e pedidos de uma lanchonete
# Software Básico - UMC

# Construído por: 
#Gustavo Vieira Diaciunas


#Olá , deixei uma anotação pra cada def, com alguma notação de como funciona, caso queira ver, é só olhar no código.

#também serviu como mapa mental, para eu não me perder no código, e também para você entender melhor o que cada função faz.

ARQ_USUARIOS ='txt_adm.txt'
ARQ_PRODUTOS ='txt_prod.txt'
ARQ_PEDIDOS ='txt_ped.txt'


# ---------------------------------------------------------------
# AUX FUNCTIONS (Verificação , validação e formatação dos dados usados no sistema)
# ---------------------------------------------------------------

def ler_linhas(nome_arquivo):
    # cria o arquivo vazio se não existir e devolve as linhas

    arquivo = open(nome_arquivo, 'a')
    arquivo.close()

    arquivo = open(nome_arquivo, 'r')
    linhas = arquivo.readlines()
    arquivo.close()
    return linhas

def garantir_quebra_de_linha(nome_arquivo):

    # evita que um novo registro grude na última linha do txt, caso ela não termine com '\n'
    linhas = ler_linhas(nome_arquivo)
    if len(linhas) > 0:
        ultima = linhas[len(linhas) - 1]
        if ultima[len(ultima) - 1] != '\n':
            arquivo = open(nome_arquivo, 'a')
            arquivo.write('\n')
            arquivo.close()

def campo_valido(texto):

    # impede se for vazio, só espaços, nem ter ';' (pq quebra o arquivo)
    if texto.strip() == '':
        return False
    if ';' in texto:
        return False
    return True

def preco_valido(texto):

    # recebe o texto já com ponto decimal e faz a validação ANTES de converter
    if texto.count('.') > 1:
        return False
    if texto.startswith('.') or texto.endswith('.'):
        return False
    sem_ponto = texto.replace('.', '')
    if not sem_ponto.isdigit():
        return False
    partes = texto.split('.')
    if len(partes) == 2 and len(partes[1]) > 2:
        return False
    return float(texto) > 0

def formatar_valor(valor):

    # devolve o valor com 2 casas e ponto decimal (ex: 24.9 -> '24.90')
    centavos = int(round(valor * 100))
    reais = centavos // 100
    resto = centavos % 100
    texto_resto = str(resto)
    if resto < 10:
        texto_resto = '0' + texto_resto
    return str(reais) + '.' + texto_resto

def perguntar_sim_nao(pergunta):
    # devolve True se o usuário digitar 's' e False se digitar 'n'
    resposta = ''
    while resposta != 's' and resposta != 'n':
        resposta = input(pergunta + ' (s/n): ').strip().lower()
        if resposta != 's' and resposta != 'n':
            print('Digite apenas s ou n.')
    return resposta == 's'


# ---------------------------------------------------------------
# USERS (Aqui fica a parte do login e todo o cadastro de colaboradores)
# ---------------------------------------------------------------


def login():

    # devolve [perfil, nome] se der certo, ou lista vazia se falhar
    print('\n===== LOGIN =====')
    #inputs
    nome = input('Login: ').strip()
    senha = input('Senha: ').strip()
    #validação - vazio
    if nome == '' or senha == '':
        return []

    linhas = ler_linhas(ARQ_USUARIOS)
    for linha in linhas:
        dados = linha.strip().split(';')
        if len(dados) == 3:
            if nome == dados[0] and senha == dados[1]:
                return [dados[2], nome]
    return []

def login_existe(nome):

    #verifica se o login já existe no arquivo de usuários
    linhas = ler_linhas(ARQ_USUARIOS)
    for linha in linhas:
        dados = linha.strip().split(';')
        if len(dados) == 3:
            if dados[0] == nome:
                return True
    return False

def cadastrar_colaborador():

    #cadastra um novo colaborador no arquivo de usuários
    print('\n===== CADASTRAR COLABORADOR =====')
    nome = input('Login do colaborador: ').strip()
    if not campo_valido(nome):
        print('Erro: login vazio ou com ";".')
        return

    if login_existe(nome):
        print('Erro: esse login já existe.')
        return

    senha = input('Senha: ').strip()
    if not campo_valido(senha):
        print('Erro: senha vazia ou com ";".')
        return

    garantir_quebra_de_linha(ARQ_USUARIOS)
    arquivo = open(ARQ_USUARIOS, 'a')
    arquivo.write(nome + ';' + senha + ';COLABORADOR\n')
    arquivo.close()
    print('Colaborador cadastrado com sucesso!')

def listar_colaboradores():

    # lista todos os colaboradores cadastrados, ou informa que não tem nenhum
    print('\n===== COLABORADORES =====')
    linhas = ler_linhas(ARQ_USUARIOS)
    encontrados = 0
    for linha in linhas:
        dados = linha.strip().split(';')
        if len(dados) == 3 and dados[2] == 'COLABORADOR':
            print(dados[0])
            encontrados = encontrados + 1
    if encontrados == 0:
        print('Nenhum colaborador cadastrado.')

def excluir_colaborador():

    # permite excluir um colaborador existente, após confirmação do usuário
    print('\n===== EXCLUIR COLABORADOR =====')
    nome = input('Login do colaborador: ').strip()
    linhas = ler_linhas(ARQ_USUARIOS)
    posicao = -1
    for i in range(len(linhas)):
        dados = linhas[i].strip().split(';')
        if len(dados) == 3 and dados[0] == nome and dados[2] == 'COLABORADOR':
            posicao = i
            break

    if posicao == -1:
        print('Colaborador não encontrado.')
        return

    if perguntar_sim_nao('Confirmar exclusão?'):
        novas_linhas = []
        for i in range(len(linhas)):
            if i != posicao:
                novas_linhas.append(linhas[i])
        arquivo = open(ARQ_USUARIOS, 'w')
        arquivo.writelines(novas_linhas)
        arquivo.close()
        print('Colaborador excluído com sucesso!')
    else:
        print('Exclusão cancelada.')
     
# ---------------------------------------------------------------
# PROD (Aqui fica a parte de cadastro, alteração, exclusão e consulta de produtos)
# -------------------------------------------------------


def buscar_produto(codigo):

    # devolve a posição da linha no arquivo, ou -1 se não achar
    linhas = ler_linhas(ARQ_PRODUTOS)
    for i in range(len(linhas)):
        dados = linhas[i].strip().split(';')
        if len(dados) == 3 and dados[0] == codigo:
            return i
    return -1

def mostrar_produto(dados):
 
    # mostra os produtos, formatando o preço com vírgula
    print(dados[0] + ' - ' + dados[1] + ' - R$ ' + dados[2].replace('.', ','))

def listar_produtos():

    # lista todos os produtos cadastrados, ou informa que não tem nenhum
    print('\n===== CARDÁPIO =====')
    linhas = ler_linhas(ARQ_PRODUTOS)
    encontrados = 0
    for linha in linhas:
        dados = linha.strip().split(';')
        if len(dados) == 3:
            mostrar_produto(dados)
            encontrados = encontrados + 1
    if encontrados == 0:
        print('Nenhum produto cadastrado.')

def cadastrar_produto():

    #cadastra um novo produto no arquivo de produtos
    print('\n===== CADASTRAR PRODUTO =====')
    codigo = input('Código (apenas números): ').strip()
    if not codigo.isdigit():
        print('Erro: o código deve conter apenas números e não pode ser vazio.')
        return
    if buscar_produto(codigo) != -1:
        print('Erro: já existe um produto com esse código.')
        return

    descricao = input('Descrição: ').strip()
    if not campo_valido(descricao):
        print('Erro: descrição vazia ou com ";".')
        return

    preco = input('Preço unitário: ').strip().replace(',', '.')
    if not preco_valido(preco):
        print('Erro: preço inválido. Use um número maior que zero.')
        return

    garantir_quebra_de_linha(ARQ_PRODUTOS)
    arquivo = open(ARQ_PRODUTOS, 'a')
    arquivo.write(codigo + ';' + descricao + ';' + formatar_valor(float(preco)) + '\n')
    arquivo.close()
    print('Produto cadastrado com sucesso!')

def consultar_produtos():

    # permite consultar todos os produtos ou apenas um específico pelo código
    print('\n===== CONSULTAR PRODUTOS =====')
    print('1 - Consulta geral')
    print('2 - Consulta por código')
    opcao = input('Opção: ').strip()

    if opcao == '1':
        listar_produtos()
    elif opcao == '2':
        codigo = input('Código: ').strip()
        posicao = buscar_produto(codigo)
        if posicao == -1:
            print('Produto não encontrado.')
        else:
            linhas = ler_linhas(ARQ_PRODUTOS)
            mostrar_produto(linhas[posicao].strip().split(';'))
    else:
        print('Opção inválida.')

def alterar_produto():

    # permite alterar a descrição e/ou preço de um produto existente, mantendo o código
    print('\n===== ALTERAR PRODUTO =====')
    codigo = input('Código do produto: ').strip()
    posicao = buscar_produto(codigo)
    if posicao == -1:
        print('Produto não encontrado.')
        return

    linhas = ler_linhas(ARQ_PRODUTOS)
    dados = linhas[posicao].strip().split(';')
    print('Dados atuais:')
    mostrar_produto(dados)

    nova_desc = input('Nova descrição (Enter para manter): ').strip()
    novo_preco = input('Novo preço (Enter para manter): ').strip().replace(',', '.')

    if nova_desc == '':
        nova_desc = dados[1]
    elif not campo_valido(nova_desc):
        print('Erro: descrição inválida (não pode ter ";").')
        return

    if novo_preco == '':
        novo_preco = dados[2]
    elif not preco_valido(novo_preco):
        print('Erro: preço inválido. Use um número maior que zero.')
        return
    else:
        novo_preco = formatar_valor(float(novo_preco))

    if nova_desc == dados[1] and novo_preco == dados[2]:
        print('Nada foi alterado.')
        return

    if perguntar_sim_nao('Confirmar alteração?'):
        linhas[posicao] = dados[0] + ';' + nova_desc + ';' + novo_preco + '\n'
        arquivo = open(ARQ_PRODUTOS, 'w')
        arquivo.writelines(linhas)
        arquivo.close()
        print('Produto alterado com sucesso!')
    else:
        print('Alteração cancelada.')

def excluir_produto():

    # permite excluir um produto existente, após confirmação do usuário
    print('\n===== EXCLUIR PRODUTO =====')
    codigo = input('Código do produto: ').strip()
    posicao = buscar_produto(codigo)
    if posicao == -1:
        print('Produto não encontrado.')
        return

    linhas = ler_linhas(ARQ_PRODUTOS)
    mostrar_produto(linhas[posicao].strip().split(';'))

    if perguntar_sim_nao('Confirmar exclusão?'):
        novas_linhas = []
        for i in range(len(linhas)):
            if i != posicao:
                novas_linhas.append(linhas[i])
        arquivo = open(ARQ_PRODUTOS, 'w')
        arquivo.writelines(novas_linhas)
        arquivo.close()
        print('Produto excluído com sucesso!')
    else:
        print('Exclusão cancelada.')


# ---------------------------------------------------------------
# REQUESTS (Aqui fica a parte de geração de pedidos e listagem de pedidos)
# ---------------------------------------------------------------


def proximo_id_pedido():

    # pega o maior número de pedido já gravado e soma 1
    linhas = ler_linhas(ARQ_PEDIDOS)
    maior = 0
    for linha in linhas:
        dados = linha.strip().split(';')
        if len(dados) == 3 and dados[0] == 'PEDIDO' and dados[1].isdigit():
            if int(dados[1]) > maior:
                maior = int(dados[1])
    return maior + 1

def gerar_pedido(colaborador):

    # permite gerar um pedido, adicionando produtos e quantidades, calculando o total e gravando no arquivo de pedidos
    print('\n===== GERAR PEDIDO =====')
    listar_produtos()

    itens = []    # linhas ITEM que serão gravadas no arquivo
    telas = []    # linhas que serão exibidas ao final
    total = 0.0

    adicionando = True
    while adicionando:
        codigo = input('\nCódigo do produto (F para finalizar): ').strip()
        if codigo.lower() == 'f':
            adicionando = False
        else:
            posicao = buscar_produto(codigo)
            if posicao == -1:
                print('Produto não encontrado.')
            else:
                linhas = ler_linhas(ARQ_PRODUTOS)
                dados = linhas[posicao].strip().split(';')
                qtd_texto = input('Quantidade: ').strip()
                if not qtd_texto.isdigit() or int(qtd_texto) <= 0:
                    print('Erro: a quantidade deve ser um número inteiro positivo.')
                else:
                    quantidade = int(qtd_texto)
                    subtotal = quantidade * float(dados[2])
                    total = total + subtotal
                    itens.append('ITEM;' + dados[0] + ';' + dados[1] + ';' + str(quantidade) + ';' + dados[2] + ';' + formatar_valor(subtotal) + '\n')
                    telas.append(dados[0] + '  ' + dados[1] + '  ' + str(quantidade) + ' x R$ ' + dados[2].replace('.', ',') + ' = R$ ' + formatar_valor(subtotal).replace('.', ','))
                    print('Item adicionado.')

    if len(itens) == 0:
        print('Pedido cancelado: nenhum item foi adicionado.')
        return

    numero = proximo_id_pedido()
    registro = ['PEDIDO;' + str(numero) + ';' + colaborador + '\n']
    for item in itens:
        registro.append(item)
    registro.append('TOTAL;' + formatar_valor(total) + '\n')
    registro.append('FIM_PEDIDO\n')

    garantir_quebra_de_linha(ARQ_PEDIDOS)
    arquivo = open(ARQ_PEDIDOS, 'a')
    arquivo.writelines(registro)
    arquivo.close()

    print('\n===== LANCHONETE | PEDIDO Nº ' + str(numero) + ' =====')
    print('Colaborador: ' + colaborador)
    for tela in telas:
        print(tela)
    print('TOTAL DO PEDIDO: R$ ' + formatar_valor(total).replace('.', ','))
    print('Pedido registrado com sucesso!')

def listar_pedidos():
   
    # lista todos os pedidos registrados, mostrando o número, colaborador e total
    print('\n===== LISTAR PEDIDOS =====')
    linhas = ler_linhas(ARQ_PEDIDOS)
    i = 0
    while i < len(linhas):
        dados = linhas[i].strip().split(';')
        if len(dados) == 3 and dados[0] == 'PEDIDO':
            numero = dados[1]
            colaborador = dados[2]
            total = ''
            j = i + 1
            while j < len(linhas):
                subdados = linhas[j].strip().split(';')
                if len(subdados) == 2 and subdados[0] == 'TOTAL':
                    total = subdados[1]
                    break
                j += 1
            print('Pedido Nº ' + numero + ' | Colaborador: ' + colaborador + ' | Total: R$ ' + total.replace('.', ','))
            i = j + 1
        else:
            i += 1

def excluir_pedido():
 
    # permite excluir um pedido existente, após confirmação do usuário
    print('\n===== EXCLUIR PEDIDO =====')
    numero = input('Número do pedido: ').strip()
    linhas = ler_linhas(ARQ_PEDIDOS)
    posicao_inicio = -1
    posicao_fim = -1
    for i in range(len(linhas)):
        dados = linhas[i].strip().split(';')
        if len(dados) == 3 and dados[0] == 'PEDIDO' and dados[1] == numero:
            posicao_inicio = i
        if posicao_inicio != -1 and len(dados) == 1 and dados[0] == 'FIM_PEDIDO':
            posicao_fim = i
            break

    if posicao_inicio == -1 or posicao_fim == -1:
        print('Pedido não encontrado.')
        return

    if perguntar_sim_nao('Confirmar exclusão do pedido Nº ' + numero + '?'):
        novas_linhas = []
        for i in range(len(linhas)):
            if i < posicao_inicio or i > posicao_fim:
                novas_linhas.append(linhas[i])
        arquivo = open(ARQ_PEDIDOS, 'w')
        arquivo.writelines(novas_linhas)
        arquivo.close()
        print('Pedido excluído com sucesso!')
    else:
        print('Exclusão cancelada.')

def total_vendas():
 
    # calcula o total de vendas somando todos os pedidos
    linhas = ler_linhas(ARQ_PEDIDOS)
    total_vendas = 0.0
    for linha in linhas:
        dados = linha.strip().split(';')
        if len(dados) == 2 and dados[0] == 'TOTAL':
            total_vendas += float(dados[1])
    print('Total de vendas: R$ ' + formatar_valor(total_vendas).replace('.', ','))

# ---------------------------------------------------------------
# MENUS(Aqui ficam os menus de navegação do sistema, tanto para o administrador quanto para o colaborador)
# ---------------------------------------------------------------

def menu_adm():

    #menu do administrador, com opções de cadastro, consulta, alteração e exclusão de produtos, além de cadastro de colaboradores
    opcao = ''
    while opcao != '0':
        print('\n===== LANCHONETE | ADMINISTRADOR =====')
        print('1 - Cadastrar produto')
        print('2 - Consultar produtos')
        print('3 - Alterar produto')
        print('4 - Excluir produto')
        print('5 - Cadastrar colaborador')
        print('6 - Listar colaboradores')
        print('7 - Excluir colaborador')
        print('8 - Listar pedidos')
        print('9 - Excluir pedido')
        print('10 - Total de vendas')
        print('0 - Sair da conta')
        opcao = input('Opção: ').strip()

        if opcao == '1':
            cadastrar_produto()
        elif opcao == '2':
            consultar_produtos()
        elif opcao == '3':
            alterar_produto()
        elif opcao == '4':
            excluir_produto()
        elif opcao == '5':
            cadastrar_colaborador()
        elif opcao == '6':
            listar_colaboradores()
        elif opcao == '7':
            excluir_colaborador()
        elif opcao == '8':
            listar_pedidos()
        elif opcao == '9':
            excluir_pedido()
        elif opcao == '10':
            total_vendas()
        elif opcao == '0':
            print('Saindo da conta...')
        else:
            print('Opção inválida.')

def menu_colaborador(nome):
   
    #menu do colaborador, com opções de consulta de produtos e geração de pedidos
    opcao = ''
    while opcao != '0':
        print('\n===== LANCHONETE | COLABORADOR =====')
        print('1 - Consultar produtos')
        print('2 - Gerar pedido')
        print('0 - Sair da conta')
        opcao = input('Opção: ').strip()

        if opcao == '1':
            listar_produtos()
        elif opcao == '2':
            gerar_pedido(nome)
        elif opcao == '0':
            print('Saindo da conta...')
        else:
            print('Opção inválida.')

def menu_inicial():
  
    # menu inicial do sistema, onde o user escolhe entre realizar login ou encerrar o programa
    opcao = ''
    while opcao != '0':
        print('\n===== LANCHONETE =====')
        print('1 - Realizar login')
        print('0 - Encerrar programa')
        opcao = input('Opção: ').strip()

        if opcao == '1':
            resultado = login()
            if len(resultado) == 0:
                print('Login ou senha inválidos. Tente novamente.')
            elif resultado[0] == 'ADM':
                print('Bem-vindo, ' + resultado[1] + '!')
                menu_adm()
            elif resultado[0] == 'COLABORADOR':
                print('Bem-vindo, ' + resultado[1] + '!')
                menu_colaborador(resultado[1])
            else:
                print('Perfil desconhecido no arquivo de usuários.')
        elif opcao == '0':
            print('Programa encerrado.')
        else:
            print('Opção inválida.')


#Falta implementar registro de LOG de alterações, exclusões e cadastros, para fins de auditoria.


#                        << START >>
#---------------------------------------------------------------
menu_inicial()
#---------------------------------------------------------------
