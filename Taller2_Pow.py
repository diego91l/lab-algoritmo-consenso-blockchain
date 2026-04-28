import hashlib
import time

class Bloque:

    def __init__(self, indice, datos, hash_previo, dificultad):
        self.indice = indice
        self.datos = datos
        self.hash_previo = hash_previo
        self.nonce = 0
        self.dificultad = dificultad
        self.hash = self.minar()

    def calcular_hash(self):
        contenido = (
            str(self.indice)+
            self.datos+
            self.hash_previo+
            str(self.nonce)
        )

        return hashlib.sha256(
            contenido.encode()
        ).hexdigest()


    def minar(self):

        objetivo="0"*self.dificultad

        print(f"\n⛏️ Minando bloque {self.indice}...")

        while True:

            hash_actual=self.calcular_hash()

            # mostrar progreso cada 10000 intentos
            if self.nonce % 10000 == 0:
                print(
                    f"Nonce: {self.nonce} -> {hash_actual[:15]}..."
                )

            if hash_actual.startswith(objetivo):

                print("\n✅ Bloque minado")
                print("Nonce encontrado:",self.nonce)
                print("Hash válido:",hash_actual)

                return hash_actual

            self.nonce +=1



class Blockchain:

    def __init__(self,dificultad):
        self.dificultad=dificultad
        self.cadena=[self.genesis()]


    def genesis(self):
        return Bloque(
            0,
            "Bloque Génesis",
            "0",
            self.dificultad
        )


    def agregar_bloque(self,datos):

        previo=self.cadena[-1]

        nuevo=Bloque(
            len(self.cadena),
            datos,
            previo.hash,
            self.dificultad
        )

        self.cadena.append(nuevo)


    def mostrar_cadena(self):

        print("\n🔗 BLOCKCHAIN COMPLETA")

        for bloque in self.cadena:

            print("\n---------------------")
            print("Bloque:",bloque.indice)
            print("Datos:",bloque.datos)
            print("Nonce:",bloque.nonce)
            print("Hash:",bloque.hash[:30],"...")
            print(
                "Hash previo:",
                bloque.hash_previo[:30],
                "..."
            )


# ----------------------------

print("SIMULADOR PROOF OF WORK")

dificultad=int(
 input("Ingrese dificultad (ej 4): ")
)

num_bloques=int(
 input("¿Cuántas transacciones desea minar?: ")
)

inicio=time.time()

red=Blockchain(dificultad)

for i in range(num_bloques):

    datos=input(
      f"\nIngrese transacción {i+1}: "
    )

    red.agregar_bloque(datos)

fin=time.time()

red.mostrar_cadena()

print(
 "\nTiempo total minería:",
 round(fin-inicio,2),
 "segundos"
)