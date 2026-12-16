
import re

def validar_cpf(cpf):
    # Remove caracteres não numéricos
    cpf = re.sub(r'\D', '', cpf)

    # Verifica se tem 11 dígitos
    if not re.fullmatch(r'\d{11}', cpf):
        return False

    # Verifica se todos os dígitos são iguais
    if cpf == cpf[0] * 11:
        return False

    # Cálculo do primeiro dígito verificador
    soma1 = sum(int(cpf[i]) * (10 - i) for i in range(9))
    digito1 = (soma1 * 10 % 11) % 10

    # Cálculo do segundo dígito verificador
    soma2 = sum(int(cpf[i]) * (11 - i) for i in range(10))
    digito2 = (soma2 * 10 % 11) % 10

    # Verifica os dígitos verificadores
    return cpf[-2:] == f"{digito1}{digito2}"


# Loop interativo
while True:
    entrada = input("Digite um CPF (ou 'sair' para encerrar): ")

    if entrada.strip().lower() == 'sair':
        print("Encerrando validação de CPF.")
        break

    if validar_cpf(entrada):
        print(f"O CPF '{entrada}' é válido!\n")
    else:
        print(f"O CPF '{entrada}' é inválido.\n")
