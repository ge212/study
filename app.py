import os

def exibir_nome_do_programa():
    print('Sabor Express\n')

restaurantes = [{'nome': 'praça', 'categoria': 'japonesa', 'ativo':False},
                { 'nome': 'coreu', 'categoria': 'Americana', 'ativo': True},
                { 'nome': 'bulls', 'categoria': 'italiana', 'ativo':False}]

def exibir_opcoes():
    print('1. Cadastrar restaurante')
    print('2. Listar restaurante')
    print('3. Ativar restaurante')
    print('4. Sair')


def finalizar_app():
    exibir_texto('Finalizando programa')

def opcao_invalida():
    print('opcão invalida')
    voltar_ao_menu()


def voltar_ao_menu():
    input('digite uma tecla para voltar ao menu principal\n ')
    main()

def exibir_texto(texto):
    os.system('cls')
    print(texto)
    print()

def  Cadastrar_novo_restaurante():
    exibir_texto('Cadastro de novos restaurantes: ')
    nome_do_restaurante = input('digita o nome que dejesa cadastrar: ')
    categoria = input(f'digite o nome da categoria do restaurante {nome_do_restaurante} ')
    dados_restaurante = {'nome': nome_do_restaurante, 'categoria': categoria,'ativo': False}
    restaurantes.append(dados_restaurante)
    print(f'o restaurante {nome_do_restaurante} foi cadastrado com sucesso')
    voltar_ao_menu()



def listar_restaurantes():
    exibir_texto('listando restaurantes:')

    for i in restaurantes:
        nome_restaurantes = i['nome']
        categoria = i['categoria']
        ativo = i['ativo']
        print(f'- {nome_restaurantes} | {categoria} | {ativo}')
    voltar_ao_menu()

def alternar_estado():
    exibir_texto('Alterando estado do restaurante')
    nome_restaurante = input('digite o nome do restaurante que dejesa alterar o estado:')
    restaurantes_encontrado = False

    for restaurante in restaurantes:
        if nome_restaurante == restaurante['nome']:
            restaurantes_encontrado = True
            restaurante['ativo'] = not  restaurante['ativo']
            mensage = f'o restaurante {nome_restaurante} foi ativado com sucesso ' if restaurante['ativo'] else f'o restaurante foi desativado com sucesso'
            print(mensage)

    if not restaurantes_encontrado:
        print('O restaurante não foi encontrado')

    voltar_ao_menu()

def main():
    os.system('cls')
    exibir_nome_do_programa()
    exibir_opcoes()

    try:
        opcao_escolhida = int(input('Escolha uma opção: '))

        if opcao_escolhida == 1:
            Cadastrar_novo_restaurante()

        elif opcao_escolhida == 2:
            listar_restaurantes()
        elif opcao_escolhida == 3:
            alternar_estado()
        elif opcao_escolhida == 4:
            finalizar_app()
        else:
            opcao_invalida()
    except ValueError:
        print('precisa digitar um numero')




if __name__ == '__main__':
    main()


    