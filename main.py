
def leggi_stabilimento(nome_file):
    infile = open(nome_file, 'r', encoding='utf-8')

    lista_file = []
    contatore_file = 1
    for line in infile:
        line = line.rstrip()
        campo = line.split(',')
        fila = {'pos': contatore_file,  # 'pos' indica la posizione della riga per non dover riscorrere la lista di diz
                'n_o': int(campo[0]),
                'costo_o': int(campo[1]),
                'n_s': int(campo[2]),
                'costo_s': int(campo[3])}
        lista_file.append(fila)
        contatore_file += 1

    infile.close()
    return lista_file


def leggi_ingressi_uscite(nome_file, l_file):
    infile = open(nome_file, 'r', encoding='utf-8')

    totale = 0
    lista_richieste = []
    for line in infile:
        line = line.rstrip()
        campo = line.split(',')
        if len(campo) == 4:
            # è un ingresso
            richiesta_o = int(campo[1])
            richiesta_s = int(campo[2])
            richiesta_budget = int(campo[3])

            assegnato = False
            for fila in l_file:
                preventivo = richiesta_o * fila['costo_o'] + richiesta_s * fila['costo_s']
                if fila['n_o'] >= richiesta_o and fila
                    ['n_s'] >= richiesta_s and preventivo <= richiesta_budget and not assegnato:
                    # richiesta soddisfatta
                    print(f"Il cliente {campo[0]} è in fila {fila['pos']}")
                    assegnato = True
                    fila['n_o'] -= richiesta_o
                    fila['n_s'] -= richiesta_s

                    richiesta = {'n_o': richiesta_o,
                                 'n_s': richiesta_s,
                                 'nome': campo[0],
                                 'fila': fila['pos']}
                    lista_richieste.append(richiesta)
                    totale += preventivo

            if not assegnato:
                print(f"Il cliente {campo[0]} non ha trovato posto")

        else:
            # è in uscita
            print(f"Il cliente {campo[0]} è uscito")

            for richiesta in lista_richieste:
                if richiesta['nome'] == campo[0]:
                    # prendere fila della persona e aggiornare i valori
                    fila_X = richiesta['fila'] - 1
                    l_file[fila_X]['n_o'] += richiesta['n_o']
                    l_file[fila_X]['n_s'] += richiesta['n_s']

    print(f"L'incasso della giornata è {totale}£")
    infile.close()


def main():
    lista_file = leggi_stabilimento('stabilimento.txt')
    leggi_ingressi_uscite('ingressi-uscite.txt', lista_file)

main()
