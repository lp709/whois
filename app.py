from datetime import datetime

import whois


def formatar_data(valor):
    if valor is None:
        return "—"
    if isinstance(valor, list):
        datas = [v for v in valor if v is not None]
        if not datas:
            return "—"
        valor = min(datas) if all(isinstance(v, datetime) for v in datas) else datas[0]
    if isinstance(valor, datetime):
        return valor.strftime("%Y-%m-%d")
    return str(valor)


def formatar_lista(valor, minusculas=False):
    if not valor:
        return "—"
    if isinstance(valor, str):
        return valor
    itens = {str(v) for v in valor if v}
    if minusculas:
        itens = {v.lower() for v in itens}
    return ", ".join(sorted(itens))


def consultar_dominio(dominio):
    dominio = dominio.strip().lower()
    if not dominio:
        print("Nenhum domínio introduzido.")
        return

    try:
        info = whois.whois(dominio)
    except Exception as e:
        print(f"Erro ao consultar {dominio}: {e}")
        return

    print(f"\nInformações para: {dominio}")
    print("-" * 40)
    print(f"Registrador:  {info.registrar or '—'}")
    print(f"Organização:  {info.org or '—'}")
    print(f"Criação:      {formatar_data(info.creation_date)}")
    print(f"Expiração:    {formatar_data(info.expiration_date)}")
    print(f"Atualização:  {formatar_data(info.updated_date)}")
    print(f"Name Servers: {formatar_lista(info.name_servers, minusculas=True)}")
    print(f"Emails:       {formatar_lista(info.emails)}")
    print(f"País:         {info.country or '—'}")
    print(f"Estado:       {formatar_lista(info.status)}")


if __name__ == "__main__":
    alvo = input("Introduz o domínio (ex: google.com): ")
    consultar_dominio(alvo)
