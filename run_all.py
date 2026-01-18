# Runner para os exercícios da pasta atividade-pratica-dois-escola-da-nuvem

import os
import runpy

script_dir = os.path.dirname(os.path.abspath(__file__))
modules = ['conversor_moeda.py', 'calculadora_desconto.py', 'media_escolar.py', 'consumo_combustivel.py']


def main():
    print("Executando todos os exercícios de atividade-pratica-dois-escola-da-nuvem:\n")
    for m in modules:
        path = os.path.join(script_dir, m)
        print(f"--- Executando: {m} ---")
        runpy.run_path(path, run_name='__main__')
        print()


if __name__ == '__main__':
    main()
