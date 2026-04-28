class Puesto:
    def __init__(self, codigo, descripcion, area, plazas, sueldo):
        self.codigo = codigo
        self.descripcion = descripcion
        self.area = area
        self.plazas = plazas
        self.sueldo = sueldo

    def mostrar(self):
        print(f"  Cod:{self.codigo} | {self.descripcion} | {self.area} | Plazas:{self.plazas} | S/.{self.sueldo:.2f} | Total:S/.{self.plazas*self.sueldo:.2f}")


lista = []

lista.append(Puesto(101, "desarrollador web",       "tecnologia",      3, 1000))
lista.append(Puesto(102, "analista de datos",        "sistemas",       2, 2000))
lista.append(Puesto(103, "disenador grafico",        "marketing",      2, 3000))
lista.append(Puesto(104, "contador ",         "finanzas",              1, 4000))
lista.append(Puesto(105, "asistente administrativo", "administracion", 4, 5000))
lista.append(Puesto(106, "gerente de ventas",        "comercial",      1, 6000))


def AgregaPuesto():
    print("\n--- Agregar Puesto ---")
    cod = input("Codigo: ")
    if not cod.isdigit() or int(cod) <= 0:
        print("Codigo invalido"); return
    cod = int(cod)
    desc = input("Descripcion: ")
    if len(desc) < 3:
        print("Descripcion muy corta"); return
    area = input("Area: ")
    if len(area) < 3:
        print("Area muy corta"); return
    plazas = input("Plazas: ")
    if not plazas.isdigit() or int(plazas) <= 0:
        print("Plazas invalidas"); return
    plazas = int(plazas)
    try:
        sueldo = float(input("Sueldo: "))
        if sueldo <= 0: raise ValueError
    except:
        print("Sueldo invalido"); return

    for p in lista:
        if p.codigo == cod:
            print("Codigo ya existe"); return
        if p.descripcion.lower() == desc.lower():
            print("Descripcion ya existe"); return
        if p.area.lower() == area.lower():
            print("Area ya existe"); return

    lista.append(Puesto(cod, desc, area, plazas, sueldo))
    print("Puesto agregado.")


def MostrarTodo():
    print("\n-- Todos los Puestos --")
    if not lista:
        print("Lista vacia"); return
    for p in lista:
        p.mostrar()


def BorraPuesto():
    print("\n-- Borrar Puesto --")
    if not lista: print("Lista vacia"); return
    cod = input("Codigo a borrar: ")
    if not cod.isdigit(): print("Codigo invalido"); return
    cod = int(cod)

    n = len(lista)
    for i in range(n - 1):
        for j in range(n - 1 - i):
            if lista[j].codigo < lista[j+1].codigo:
                lista[j], lista[j+1] = lista[j+1], lista[j]

    i = 0
    encontrado = False
    while i < len(lista):
        if lista[i].codigo == cod:
            print(f"ELIMINADO: {lista[i].descripcion}")
            lista.pop(i)
            encontrado = True
        else:
            i += 1
    if not encontrado:
        print("No encontrado.")


def BuscaSueldo():
    print("\n--- Buscar por Sueldo ---")
    if not lista: print("Lista vacia"); return

    n = len(lista)
    for i in range(1, n):
        clave = lista[i]
        j = i - 1
        while j >= 0 and lista[j].sueldo < clave.sueldo:
            lista[j+1] = lista[j]
            j -= 1
        lista[j+1] = clave

    try:
        s = float(input("Sueldo a buscar: "))
    except:
        print("Sueldo invalido"); return

    izq, der, mid_enc = 0, n - 1, -1
    while izq <= der:
        mid = (izq + der) // 2
        if lista[mid].sueldo == s:
            mid_enc = mid; break
        elif lista[mid].sueldo > s:
            izq = mid + 1
        else:
            der = mid - 1

    if mid_enc == -1:
        print("No encontrado"); return

    ini = mid_enc
    while ini > 0 and lista[ini-1].sueldo == s: ini -= 1
    fin = mid_enc
    while fin < n-1 and lista[fin+1].sueldo == s: fin += 1

    print(f"Puestos con sueldo S/.{s:.2f}:")
    for i in range(ini, fin+1):
        lista[i].mostrar()


def PuestosAContratar():
    print("\n--- Puestos a Contratar ---")
    if not lista: print("Lista vacia"); return
    try:
        monto = float(input("Monto total disponible: "))
        if monto <= 0: raise ValueError
    except:
        print("Monto invalido"); return

    n = len(lista)
    for i in range(n - 1):
        mayor = i
        for j in range(i+1, n):
            if lista[j].plazas * lista[j].sueldo > lista[mayor].plazas * lista[mayor].sueldo:
                mayor = j
        lista[i], lista[mayor] = lista[mayor], lista[i]

    restante = monto
    alguno = False
    for p in lista:
        total = p.plazas * p.sueldo
        if total <= restante:
            p.mostrar()
            restante -= total
            alguno = True
    if not alguno:
        print("Ningun puesto entra en el presupuesto.")
    else:
        print(f"  Monto usado: S/.{monto - restante:.2f}  |  Restante: S/.{restante:.2f}")


while True:
    print("\n=====| MENU |=====")
    print("1. Agregar Puesto")
    print("2. Mostrar Todo")
    print("3. Borrar Puesto")
    print("4. Buscar por Sueldo")
    print("5. Puestos a Contratar")
    print("6. Salir")
    op = input("Opcion: ")
    if op == "1": AgregaPuesto()
    elif op == "2": MostrarTodo()
    elif op == "3": BorraPuesto()
    elif op == "4": BuscaSueldo()
    elif op == "5": PuestosAContratar()
    elif op == "6": print("Hasta luego."); break
    else: print("Opcion invalida.")