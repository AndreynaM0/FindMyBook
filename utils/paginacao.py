from math import ceil


def paginar_lista(lista, pagina, por_pagina):
    pagina = max(pagina, 1)
    por_pagina = min(max(por_pagina, 1), 50)

    total = len(lista)
    total_paginas = max(ceil(total / por_pagina), 1)

    inicio = (pagina - 1) * por_pagina
    fim = inicio + por_pagina
    itens = lista[inicio:fim]

    return {
        "itens": itens,
        "pagina": pagina,
        "por_pagina": por_pagina,
        "total": total,
        "total_paginas": total_paginas,
    }