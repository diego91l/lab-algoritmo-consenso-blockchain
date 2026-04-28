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
            str(self.indice) +
            self.datos +
            self.hash_previo +
            str(self.nonce)
        )

        return hashlib.sha256(
            contenido.encode()
        ).hexdigest()


    def minar(self):

        objetivo = "0" * self.dificultad

        print(f"\n⛏️ Minando bloque {self.indice}...")

        while True:

            hash_actual = self.calcular_hash()

            if self.nonce % 10000 == 0:
                print(
                  f"Nonce:{self.nonce} -> {hash_actual[:18]}..."
                )

            if hash_actual.startswith(objetivo):

                print("\n✅ Bloque minado")
                print("Nonce encontrado:", self.nonce)
                print("Hash válido:", hash_actual)

                return hash_actual

            self.nonce += 1



class Blockchain:

    def __init__(self, dificultad):
        self.dificultad = dificultad
        self.cadena = [self.crear_genesis()]


    def crear_genesis(self):

        return Bloque(
            0,
            "Bloque Génesis",
            "0",
            self.dificultad
        )


    def agregar_bloque(self, datos):

        previo = self.cadena[-1]

        nuevo = Bloque(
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
            print("Bloque:", bloque.indice)
            print("Datos:", bloque.datos)
            print("Nonce:", bloque.nonce)
            print(
                "Hash:",
                bloque.hash[:30],
                "..."
            )

            print(
                "Hash previo:",
                bloque.hash_previo[:30],
                "..."
            )


# -------------------------
# DATOS FIJOS
# -------------------------

dificultad = 4

transacciones = [
    "Ana envia 5 BTC a Luis",
    "Ana envia 5 BTC a Juan",
    "Ana envia 5 BTC a Pedro"
]

print("\nSIMULADOR PROOF OF WORK")

inicio = time.time()

red = Blockchain(dificultad)

for tx in transacciones:
    red.agregar_bloque(tx)

fin = time.time()

red.mostrar_cadena()

print(
    "\nTiempo total minería:",
    round(fin-inicio,2),
    "segundos"
)