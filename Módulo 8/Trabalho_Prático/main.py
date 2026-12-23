# ============================================================
# ATELIE SAO MIGUEL - SISTEMA DE GERENCIAMENTO
# Trabalho Pratico - Introducao a Programacao em Python
# ============================================================

ARQUIVO_USUARIOS = "usuarios.txt"
ARQUIVO_PRODUTOS = "produtos.txt"

# Set: guarda os perfis aceitos pelo sistema.
PERFIS_VALIDOS = {"gerente", "funcionario"}

# Tupla: guarda as opcoes principais do menu.
OPCOES_MENU = ("1", "2", "0")


# ------------------------- ARQUIVOS -------------------------

def carregar_usuarios():
    """Carrega os usuarios do arquivo.

    Entrada: nenhuma.
    Saida: lista de dicionarios com usuario, senha, nome e perfil.
    """
    usuarios = []

    try:
        arquivo = open(ARQUIVO_USUARIOS, "r", encoding="utf-8")
        for linha in arquivo:
            dados = linha.strip().split("|")
            if len(dados) == 4:
                usuario = {
                    "usuario": dados[0],
                    "senha": dados[1],
                    "nome": dados[2],
                    "perfil": dados[3]
                }
                usuarios.append(usuario)
        arquivo.close()
    except FileNotFoundError:
        arquivo = open(ARQUIVO_USUARIOS, "w", encoding="utf-8")
        arquivo.close()

    return usuarios


def salvar_usuarios(usuarios):
    """Salva todos os usuarios no arquivo.

    Entrada: lista de dicionarios de usuarios.
    Saida: nenhuma; grava os dados em usuarios.txt.
    """
    arquivo = open(ARQUIVO_USUARIOS, "w", encoding="utf-8")

    for usuario in usuarios:
        linha = (usuario["usuario"] + "|" + usuario["senha"] + "|" +
                 usuario["nome"] + "|" + usuario["perfil"] + "\n")
        arquivo.write(linha)

    arquivo.close()


def carregar_produtos():
    """Carrega os produtos do arquivo.

    Entrada: nenhuma.
    Saida: lista de dicionarios com codigo, nome, categoria, preco e estoque.
    """
    produtos = []

    try:
        arquivo = open(ARQUIVO_PRODUTOS, "r", encoding="utf-8")
        for linha in arquivo:
            dados = linha.strip().split("|")
            if len(dados) == 5:
                produto = {
                    "codigo": dados[0],
                    "nome": dados[1],
                    "categoria": dados[2],
                    "preco": float(dados[3]),
                    "estoque": int(dados[4])
                }
                produtos.append(produto)
        arquivo.close()
    except FileNotFoundError:
        arquivo = open(ARQUIVO_PRODUTOS, "w", encoding="utf-8")
        arquivo.close()

    return produtos


def salvar_produtos(produtos):
    """Salva todos os produtos no arquivo.

    Entrada: lista de dicionarios de produtos.
    Saida: nenhuma; grava os dados em produtos.txt.
    """
    arquivo = open(ARQUIVO_PRODUTOS, "w", encoding="utf-8")

    for produto in produtos:
        linha = (produto["codigo"] + "|" + produto["nome"] + "|" +
                 produto["categoria"] + "|" + str(produto["preco"]) +
                 "|" + str(produto["estoque"]) + "\n")
        arquivo.write(linha)

    arquivo.close()


# ------------------------- LOGIN ----------------------------

def fazer_login(usuarios):
    """Solicita usuario e senha e verifica o acesso.

    Entrada: lista de usuarios cadastrados.
    Saida: dicionario do usuario autenticado ou None se o login falhar.
    """
    print("\n========== LOGIN ==========")
    nome_usuario = input("Usuario: ").strip()
    senha = input("Senha: ").strip()

    for usuario in usuarios:
        if usuario["usuario"] == nome_usuario and usuario["senha"] == senha:
            print("\nBem-vindo(a),", usuario["nome"] + "!")
            return usuario

    print("\nUsuario ou senha incorretos.")
    return None


# ---------------------- CRUD DE USUARIOS ---------------------

def cadastrar_usuario(usuarios):
    """Cadastra um novo usuario (Create).

    Entrada: lista atual de usuarios.
    Saida: nenhuma; adiciona o usuario e atualiza o arquivo.
    """
    print("\n--- CADASTRAR USUARIO ---")
    nome_usuario = input("Nome de usuario: ").strip()

    for usuario in usuarios:
        if usuario["usuario"] == nome_usuario:
            print("Este nome de usuario ja esta cadastrado.")
            return

    senha = input("Senha: ").strip()
    nome = input("Nome completo: ").strip()
    perfil = input("Perfil (gerente/funcionario): ").strip().lower()

    if perfil not in PERFIS_VALIDOS:
        print("Perfil invalido.")
        return

    if nome_usuario == "" or senha == "" or nome == "":
        print("Nenhum campo pode ficar vazio.")
        return

    novo_usuario = {
        "usuario": nome_usuario,
        "senha": senha,
        "nome": nome,
        "perfil": perfil
    }

    usuarios.append(novo_usuario)
    salvar_usuarios(usuarios)
    print("Usuario cadastrado com sucesso.")


def listar_usuarios(usuarios):
    """Mostra os usuarios cadastrados (Read).

    Entrada: lista de usuarios.
    Saida: nenhuma; imprime os registros na tela.
    """
    print("\n--- USUARIOS CADASTRADOS ---")

    if len(usuarios) == 0:
        print("Nenhum usuario cadastrado.")
        return

    for usuario in usuarios:
        print("Usuario:", usuario["usuario"])
        print("Nome:", usuario["nome"])
        print("Perfil:", usuario["perfil"])
        print("-------------------------")


def atualizar_usuario(usuarios):
    """Altera os dados de um usuario (Update).

    Entrada: lista de usuarios.
    Saida: nenhuma; atualiza o registro e o arquivo quando encontrado.
    """
    print("\n--- ATUALIZAR USUARIO ---")
    nome_usuario = input("Digite o usuario que deseja alterar: ").strip()

    for usuario in usuarios:
        if usuario["usuario"] == nome_usuario:
            print("Deixe vazio o campo que nao deseja alterar.")
            novo_nome = input("Novo nome (" + usuario["nome"] + "): ").strip()
            nova_senha = input("Nova senha: ").strip()
            novo_perfil = input("Novo perfil (" + usuario["perfil"] + "): ").strip().lower()

            if novo_nome != "":
                usuario["nome"] = novo_nome
            if nova_senha != "":
                usuario["senha"] = nova_senha
            if novo_perfil != "":
                if novo_perfil in PERFIS_VALIDOS:
                    usuario["perfil"] = novo_perfil
                else:
                    print("Perfil invalido. O perfil anterior foi mantido.")

            salvar_usuarios(usuarios)
            print("Usuario atualizado.")
            return

    print("Usuario nao encontrado.")


def excluir_usuario(usuarios, usuario_logado):
    """Exclui um usuario (Delete), sem permitir excluir o proprio login.

    Entrada: lista de usuarios e dicionario do usuario logado.
    Saida: nenhuma; remove o registro e atualiza o arquivo se confirmado.
    """
    print("\n--- EXCLUIR USUARIO ---")
    nome_usuario = input("Digite o usuario que deseja excluir: ").strip()

    if nome_usuario == usuario_logado["usuario"]:
        print("Voce nao pode excluir o usuario que esta utilizando.")
        return

    for usuario in usuarios:
        if usuario["usuario"] == nome_usuario:
            confirmacao = input("Confirma a exclusao? (s/n): ").strip().lower()
            if confirmacao == "s":
                usuarios.remove(usuario)
                salvar_usuarios(usuarios)
                print("Usuario excluido.")
            else:
                print("Exclusao cancelada.")
            return

    print("Usuario nao encontrado.")


# ---------------------- CRUD DE PRODUTOS --------------------

def cadastrar_produto(produtos):
    """Cadastra um produto (Create).

    Entrada: lista atual de produtos.
    Saida: nenhuma; adiciona o produto e atualiza o arquivo.
    """
    print("\n--- CADASTRAR PRODUTO ---")
    codigo = input("Codigo: ").strip()

    for produto in produtos:
        if produto["codigo"] == codigo:
            print("Ja existe um produto com esse codigo.")
            return

    nome = input("Nome do produto: ").strip()
    categoria = input("Categoria: ").strip()

    try:
        preco = float(input("Preco (ex: 25.90): ").replace(",", "."))
        estoque = int(input("Quantidade em estoque: "))
    except ValueError:
        print("Preco ou quantidade invalida.")
        return

    if codigo == "" or nome == "" or categoria == "":
        print("Os campos de texto nao podem ficar vazios.")
        return

    if preco < 0 or estoque < 0:
        print("Preco e estoque nao podem ser negativos.")
        return

    novo_produto = {
        "codigo": codigo,
        "nome": nome,
        "categoria": categoria,
        "preco": preco,
        "estoque": estoque
    }

    produtos.append(novo_produto)
    salvar_produtos(produtos)
    print("Produto cadastrado com sucesso.")


def listar_produtos(produtos):
    """Mostra todos os produtos (Read).

    Entrada: lista de produtos.
    Saida: nenhuma; imprime os produtos na tela.
    """
    print("\n--- PRODUTOS CADASTRADOS ---")

    if len(produtos) == 0:
        print("Nenhum produto cadastrado.")
        return

    for produto in produtos:
        print("Codigo:", produto["codigo"])
        print("Nome:", produto["nome"])
        print("Categoria:", produto["categoria"])
        print("Preco: R$ {:.2f}".format(produto["preco"]))
        print("Estoque:", produto["estoque"])
        print("-------------------------")


def buscar_produto(produtos):
    """Busca um produto pelo codigo ou por parte do nome (Read).

    Entrada: lista de produtos.
    Saida: nenhuma; imprime os produtos encontrados.
    """
    print("\n--- BUSCAR PRODUTO ---")
    busca = input("Digite o codigo ou nome do produto: ").strip().lower()
    encontrados = []

    for produto in produtos:
        if (busca == produto["codigo"].lower() or
                busca in produto["nome"].lower()):
            encontrados.append(produto)

    if len(encontrados) == 0:
        print("Nenhum produto encontrado.")
    else:
        listar_produtos(encontrados)


def ordenar_produtos_nome(produtos):
    """Imprime os produtos em ordem alfabetica (Read).

    Entrada: lista de produtos.
    Saida: nenhuma; imprime os produtos ordenados pelo nome.
    """
    produtos_ordenados = sorted(produtos, key=lambda produto: produto["nome"].lower())
    print("\n--- PRODUTOS EM ORDEM DE NOME ---")
    listar_produtos(produtos_ordenados)


def ordenar_produtos_preco(produtos):
    """Imprime os produtos do menor para o maior preco (Read).

    Entrada: lista de produtos.
    Saida: nenhuma; imprime os produtos ordenados pelo preco.
    """
    produtos_ordenados = sorted(produtos, key=lambda produto: produto["preco"])
    print("\n--- PRODUTOS EM ORDEM DE PRECO ---")
    listar_produtos(produtos_ordenados)


def atualizar_produto(produtos):
    """Atualiza os dados de um produto (Update).

    Entrada: lista de produtos.
    Saida: nenhuma; altera o registro e atualiza o arquivo.
    """
    print("\n--- ATUALIZAR PRODUTO ---")
    codigo = input("Codigo do produto: ").strip()

    for produto in produtos:
        if produto["codigo"] == codigo:
            print("Deixe vazio o campo que nao deseja alterar.")
            nome = input("Novo nome (" + produto["nome"] + "): ").strip()
            categoria = input("Nova categoria (" + produto["categoria"] + "): ").strip()
            preco_texto = input("Novo preco: ").strip()
            estoque_texto = input("Novo estoque: ").strip()

            if nome != "":
                produto["nome"] = nome
            if categoria != "":
                produto["categoria"] = categoria

            try:
                if preco_texto != "":
                    novo_preco = float(preco_texto.replace(",", "."))
                    if novo_preco >= 0:
                        produto["preco"] = novo_preco
                    else:
                        print("Preco negativo ignorado.")
                if estoque_texto != "":
                    novo_estoque = int(estoque_texto)
                    if novo_estoque >= 0:
                        produto["estoque"] = novo_estoque
                    else:
                        print("Estoque negativo ignorado.")
            except ValueError:
                print("Valor invalido. Os campos numericos incorretos foram mantidos.")

            salvar_produtos(produtos)
            print("Produto atualizado.")
            return

    print("Produto nao encontrado.")


def excluir_produto(produtos):
    """Exclui um produto (Delete).

    Entrada: lista de produtos.
    Saida: nenhuma; remove o produto e atualiza o arquivo se confirmado.
    """
    print("\n--- EXCLUIR PRODUTO ---")
    codigo = input("Codigo do produto: ").strip()

    for produto in produtos:
        if produto["codigo"] == codigo:
            confirmacao = input("Confirma a exclusao? (s/n): ").strip().lower()
            if confirmacao == "s":
                produtos.remove(produto)
                salvar_produtos(produtos)
                print("Produto excluido.")
            else:
                print("Exclusao cancelada.")
            return

    print("Produto nao encontrado.")


# ---------------------------- MENUS -------------------------

def menu_gerente(usuarios, produtos, usuario_logado):
    """Exibe o menu completo para o gerente.

    Entrada: listas de usuarios e produtos e usuario autenticado.
    Saida: nenhuma; executa as opcoes escolhidas ate sair.
    """
    while True:
        print("\n========== MENU DO GERENTE ==========")
        print("1 - Gerenciar usuarios")
        print("2 - Gerenciar produtos")
        print("0 - Sair da conta")
        opcao = input("Escolha: ").strip()

        if opcao == "1":
            while True:
                print("\n--- GERENCIAR USUARIOS ---")
                print("1 - Cadastrar usuario")
                print("2 - Listar usuarios")
                print("3 - Atualizar usuario")
                print("4 - Excluir usuario")
                print("0 - Voltar")
                escolha = input("Escolha: ").strip()

                if escolha == "1":
                    cadastrar_usuario(usuarios)
                elif escolha == "2":
                    listar_usuarios(usuarios)
                elif escolha == "3":
                    atualizar_usuario(usuarios)
                elif escolha == "4":
                    excluir_usuario(usuarios, usuario_logado)
                elif escolha == "0":
                    break
                else:
                    print("Opcao invalida.")

        elif opcao == "2":
            menu_produtos(produtos)
        elif opcao == "0":
            print("Saindo da conta...")
            break
        else:
            print("Opcao invalida.")


def menu_funcionario(produtos):
    """Exibe apenas as operacoes permitidas ao funcionario.

    Entrada: lista de produtos.
    Saida: nenhuma; executa as opcoes escolhidas ate sair.
    """
    while True:
        print("\n========== MENU DO FUNCIONARIO ==========")
        print("1 - Gerenciar produtos")
        print("0 - Sair da conta")
        opcao = input("Escolha: ").strip()

        if opcao == "1":
            menu_produtos(produtos)
        elif opcao == "0":
            print("Saindo da conta...")
            break
        else:
            print("Opcao invalida.")


def menu_produtos(produtos):
    """Apresenta as operacoes de cadastro e consulta de produtos.

    Entrada: lista de produtos.
    Saida: nenhuma; executa as opcoes escolhidas ate voltar.
    """
    while True:
        print("\n========== MENU DE PRODUTOS ==========")
        print("1 - Cadastrar produto")
        print("2 - Listar produtos")
        print("3 - Buscar produto")
        print("4 - Listar por nome")
        print("5 - Listar por preco")
        print("6 - Atualizar produto")
        print("7 - Excluir produto")
        print("0 - Voltar")
        opcao = input("Escolha: ").strip()

        if opcao == "1":
            cadastrar_produto(produtos)
        elif opcao == "2":
            listar_produtos(produtos)
        elif opcao == "3":
            buscar_produto(produtos)
        elif opcao == "4":
            ordenar_produtos_nome(produtos)
        elif opcao == "5":
            ordenar_produtos_preco(produtos)
        elif opcao == "6":
            atualizar_produto(produtos)
        elif opcao == "7":
            excluir_produto(produtos)
        elif opcao == "0":
            break
        else:
            print("Opcao invalida.")


# -------------------------- PROGRAMA ------------------------

def iniciar_sistema():
    """Carrega os arquivos e inicia o sistema de login.

    Entrada: nenhuma.
    Saida: nenhuma; controla o funcionamento principal do programa.
    """
    usuarios = carregar_usuarios()
    produtos = carregar_produtos()

    print("======================================")
    print("       ATELIE SAO MIGUEL")
    print("       Artigos Religiosos")
    print("======================================")

    while True:
        print("\n1 - Fazer login")
        print("0 - Encerrar sistema")
        opcao = input("Escolha: ").strip()

        if opcao not in OPCOES_MENU:
            print("Opcao invalida.")
        elif opcao == "1":
            usuario_logado = fazer_login(usuarios)

            if usuario_logado is not None:
                if usuario_logado["perfil"] == "gerente":
                    menu_gerente(usuarios, produtos, usuario_logado)
                elif usuario_logado["perfil"] == "funcionario":
                    menu_funcionario(produtos)
        elif opcao == "0":
            print("Sistema encerrado. Ate logo!")
            break


# Executa o programa.
iniciar_sistema()
