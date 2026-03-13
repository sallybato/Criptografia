import base64;


def codificar(textooriginal):

    textobytes = textooriginal.encode('utf-8')

    base64_em_bytes = base64.b64encode(textobytes)

    textocodificado = base64_em_bytes.decode('utf-8')

    return textocodificado

def descodificar(textocodificado):

    textobytes = textocodificado.encode('utf-8')

    base64_em_bytes = base64.b64decode(textobytes)

    textodescodificado = base64_em_bytes.decode('utf-8')

    return textodescodificado

def menu():
    while True:
        print("\n" + "="*30)
        print("        MENU PRINCIPAL")
        print("="*30)
        print("[ 1 ] Criptografar")
        print("[ 2 ] Descriptografar")
        print("[ 0 ] Sair")
        print("="*30)
        
        opcao = input("Escolha uma opção: ")

        match opcao:
            case '1':

                texto = input("\nDigite o texto para criptografar: ")
                resultado = codificar(texto)
                print(f"-> Criptografando: {resultado}")

                
                
            case '2':
                texto = input("\nDigite o texto para descriptografar: ")
                resultado = descodificar(texto)
                print(f"-> Descriptografando: {resultado}")
                
            case '0':
                print("\nEncerrando o programa... Até logo!")
                break
                
            case _: # O underline (_) funciona como o 'default' em outras linguagens
                print("\nOpção inválida! Por favor, escolha 1, 2 ou 0.")

if __name__ == "__main__":
    menu()
