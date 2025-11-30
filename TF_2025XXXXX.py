import pandas as pd
import matplotlib.pyplot as plt
from abc import ABC, abstractmethod
import random

class DireccionPersona:
    def __init__(self, Pais, Ciudad, Direccion):
        self.Pais = Pais
        self.Ciudad = Ciudad
        self.Direccion = Direccion

    #Se pudo validar con re(expresiones regulares, pero esto no se llevo en el curso)
    @property
    def Pais(self):
        return self._Pais
    @Pais.setter
    def Pais(self, NuevoPais):
        if not NuevoPais:
            raise ValueError("No se digitó nada en pais")
        self._Pais = NuevoPais

    @property
    def Ciudad(self):
        return self._Ciudad
    @Ciudad.setter
    def Ciudad(self, NuevaCiudad):
        if not NuevaCiudad:
            raise ValueError("No se digito nada en ciudad")
        self._Ciudad = NuevaCiudad

    @property
    def Direccion(self):
        return self._Direccion
    @Direccion.setter
    def Direccion(self, NuevaDireccion):
        if not NuevaDireccion:
            raise ValueError("No se digito nada en direccion")
        self._Direccion = NuevaDireccion
        
    def __str__(self):
        return f" -> País: {self.Pais} - Ciudad: {self.Ciudad} - Dirección: {self.Direccion}"

class Persona:
    def __init__(self, Nombres, Apellidos, TipoDocumento, Documento, FechaNacimiento ,Sexo, Direccion = "Sin Direccion"):
        self.Nombres = Nombres
        self.Apellidos = Apellidos
        self.TipoDocumento = TipoDocumento
        self.Documento = Documento
        self.FechaNacimiento = FechaNacimiento
        self.Sexo = Sexo
        self.Direccion = Direccion

    @property
    def Nombres(self):
        return self._Nombres
    @Nombres.setter
    def Nombres(self, NuevosNombres):
        self._Nombres = NuevosNombres

    @property
    def Apellidos(self):
        return self._Apellidos
    @Apellidos.setter
    def Apellidos(self, NuevosApellidos):
        self._Apellidos = NuevosApellidos

    @property
    def TipoDocumento(self):
        return self._TipoDocumento
    @TipoDocumento.setter
    def TipoDocumento(self, NuevoTipoDocumento):
        if NuevoTipoDocumento not in ("DNI", "CE", "PASAPORTE"):
            raise ValueError("No se digito un tipo de documento valido")
        self._TipoDocumento = NuevoTipoDocumento 

    @property
    def Documento(self):
        return self._Documento
    @Documento.setter
    def Documento(self, NuevoDocumento):
        if self._TipoDocumento == "DNI":
            if len(NuevoDocumento) != 8:
                raise ValueError("El DNI debe de tener 8 caracteres")
        elif self._TipoDocumento in ("CE", "PASAPORTE"):    
            if len(NuevoDocumento) != 9:
                raise ValueError("El Pasaporte o Carnet de Extranjeria debe de tener 9 caracteres")    
        self._Documento = NuevoDocumento

    #Se tendria que validar con -> from datetime import datetime y eso no hemos visto en el curso
    @property
    def FechaNacimiento(self):
        return self._FechaNacimiento
    @FechaNacimiento.setter
    def FechaNacimiento(self, NuevaFechaNacimiento):
        self._FechaNacimiento = NuevaFechaNacimiento

    @property
    def Sexo(self):
        return self._Sexo
    @Sexo.setter
    def Sexo(self, NuevoSexo):
        if NuevoSexo not in ("F", "M"):
            raise ValueError("Utilice un sexo que sea valido")
        self._Sexo = NuevoSexo

    @property
    def Direccion(self):
        return self._Direccion
    @Direccion.setter
    def Direccion(self, NuevaDireccion):
        if NuevaDireccion != "Sin Direccion" and not isinstance(NuevaDireccion, DireccionPersona):
            raise ValueError("Si quiere asignar una direccion, debe cumplir nuestros parametros (Pais/Ciudad/Direccion)")
        self._Direccion = NuevaDireccion        

class Jugador(Persona, ABC):
    def __init__(self, Nombres, Apellidos, TipoDocumento, Documento, FechaNacimiento, Sexo, Celular, Correo, Saldo, Direccion = "Sin Direccion" ):
        super().__init__(Nombres, Apellidos, TipoDocumento, Documento, FechaNacimiento, Sexo, Direccion)
        self.Celular = Celular
        self.Correo = Correo 
        self.Saldo = Saldo

    @property
    def Celular(self):
        return self._Celular
    @Celular.setter
    def Celular(self, NuevoCelular):
        if len(NuevoCelular) != 9 or NuevoCelular[0] != "9":
            raise ValueError("Ingrese un celular valido") 
        self._Celular = NuevoCelular
    
    #Tambien se pudo utilizar re aca
    @property
    def Correo(self):
        return self._Correo
    @Correo.setter
    def Correo(self, NuevoCorreo):
        if "@" not in NuevoCorreo or "." not in NuevoCorreo:
            raise ValueError("Ingrese un correo electrónico válido")
        self._Correo = NuevoCorreo

    @property
    def Saldo(self):
        return self._Saldo
    @Saldo.setter
    def Saldo(self, NuevoSaldo):
        if not isinstance(NuevoSaldo, (int, float)):
            raise ValueError("El Saldo debe ser un numero")
        if NuevoSaldo<0:
            raise ValueError("El saldo debe ser positivo")
        self._Saldo = NuevoSaldo

    @abstractmethod
    
    def InfoJugador(self):
        pass

class CasaDeApuestas(Jugador):
    def __init__(self, Nombres, Apellidos, TipoDocumento, Documento, FechaNacimiento, Sexo, Celular, Correo, Saldo, NombreCasaDeApuestas, Direccion="Sin Direccion"):
        super().__init__(Nombres, Apellidos, TipoDocumento, Documento, FechaNacimiento, Sexo, Celular, Correo, Saldo, Direccion)
        self.NombreCasaDeApuestas = NombreCasaDeApuestas
        self.Historial = []

    @property
    def Historial(self):
        return self._Historial
    @Historial.setter
    def Historial(self, NuevoHistorial):
        self._Historial = NuevoHistorial

    def Recargar(self, MontoRecarga):
        if MontoRecarga<=0:
            print("Digite un monto valido")
            return
        
        self.Saldo += MontoRecarga
    
    def Retirar(self, MontoARetirar):
        if self.Saldo < 30:
            print("Tiene que tener 30 soles de saldo para retirar")
            return
        
        if MontoARetirar > self.Saldo:
            print("No tiene suficiente saldo a retirar")
            return
        
        if MontoARetirar<=0:
            print("Digite un monto valido")
            return

        self.Saldo -= MontoARetirar

    def InfoJugador(self):
        return f"""\t\n
        --------------------------------------------------------------------------------
        Nombres: {self.Nombres}
        Apellidos: {self.Apellidos}
        Tipo de Documento: {self.TipoDocumento}
        N° de Documento: {self.Documento}
        Fecha de Nacimiento: {self.FechaNacimiento}
        Sexo: {self.Sexo}
        Celular: {self.Celular}
        Direccion {self.Direccion}
        Correo: {self.Correo}

        Saldo: S/. {self.Saldo:.2f}
        --------------------------------------------------------------------------------
        """

class Ruleta:
    def __init__(self):
        pass

    def JugarRuleta(self, CAJugador):
        print("\n\t-------------------------------")
        print("\t   ~ Juego de Ruleta ~ ")
        print("\t-------------------------------")

        while True:
            try:
                Apuesta = float(input(" > ¿Cuánto desea apostar? "))

                if Apuesta <= 0:
                    raise ValueError("La apuesta debe ser mayor que 0")

                if Apuesta > CAJugador.Saldo:
                    raise ValueError("El monto apostado no puede ser mayor que su saldo disponible")

                break

            except ValueError as MensajeError:
                print(MensajeError)

        CAJugador.Saldo -= Apuesta

        Numero = random.randint(1, 36)
        print(f"\n >>> Número de la ruleta: {Numero}")

        if Numero % 2 == 0:  
            Ganancia = Apuesta * 2
            CAJugador.Saldo += Ganancia
            Resultado = "Ganó"
        else:  
            Ganancia = 0
            Resultado = "Perdió"

        HistorialRuleta = {
            "Juego": "Ruleta",
            "MontoApostado": Apuesta,
            "Resultado": Numero,
            "Ganancia Bruta": Ganancia,
            "Ganancia Neta": Ganancia-Apuesta,
            "SaldoFinal": CAJugador.Saldo
        }
        
        print(f" | ¡{Resultado}! Su saldo final es: {CAJugador.Saldo:.2f} | ")

        return HistorialRuleta
    
class Dados:
    def __init__(self):
        pass

    def JugarDados(self, CAJugador):
        print("\n\t-------------------------------")
        print("\t   ~ Juego de Dados ~ ")
        print("\t-------------------------------")

        while True:
            try:
                Apuesta = float(input(" > ¿Cuánto desea apostar? "))

                if Apuesta <= 0:
                    raise ValueError("La apuesta debe ser mayor que 0")

                if Apuesta > CAJugador.Saldo:
                    raise ValueError("El monto apostado no puede ser mayor que su saldo disponible")

                break

            except ValueError as MensajeError:
                print(MensajeError)

        CAJugador.Saldo -= Apuesta

        Dado1 = random.randint(1, 6)
        Dado2 = random.randint(1, 6)
        SumaDados = Dado1 + Dado2

        print(f"\n >>> Tirada de los dados: {Dado1} y {Dado2} (Suma: {SumaDados})")

        if SumaDados >= 7:  
            Ganancia = Apuesta * 2
            CAJugador.Saldo += Ganancia
            Resultado = "Ganó"
        else:
            Ganancia = 0
            Resultado = "Perdió"

        HistorialDados = {
            "Juego": "Dados",
            "MontoApostado": Apuesta,
            "Resultado": SumaDados,
            "Ganancia Bruta": Ganancia,
            "Ganancia Neta": Ganancia-Apuesta,
            "SaldoFinal": CAJugador.Saldo
        }

        print(f" - ¡{Resultado}! Su saldo final es: {CAJugador.Saldo:.2f} - ")

        return HistorialDados
    
def LeerExcelApuesta(NombreArchivo):
    try:
        DatosHistorial = pd.read_excel(NombreArchivo, sheet_name='HistorialJijas')
        return DatosHistorial
    except Exception as ErrorLectura:
        print("\t Error al leer el archivo", ErrorLectura)
        return None, None
    
def MostrarHistorialAntiguo(DatosHistorial):
    print("\n\t Reporte de Juegos")
    print("\t----------------------------------------------------------------------------------")
    print(DatosHistorial.to_string(index=False))
    print("\t----------------------------------------------------------------------------------")

def GraficoBarras(DatosHistorial):
    GananciaPorJuego = DatosHistorial.groupby("Juego")["Ganancia Neta"].sum()
    plt.figure()
    plt.bar(GananciaPorJuego.index, GananciaPorJuego.values)
    plt.title("Ganancia Neta por Juego")
    plt.xlabel("Juego")
    plt.ylabel("Ganancia Neta Total")
    plt.show()

def GraficoPie(DatosHistorial):
    ApostadoPorJuego = DatosHistorial.groupby("Juego")["MontoApostado"].sum()
    plt.figure()
    plt.pie(ApostadoPorJuego.values, labels=ApostadoPorJuego.index, autopct='%1.1f%%')
    plt.title("Proporción de Monto Apostado por Juego")
    plt.show()
    
def RegistrarJugador():
    print("\n\t--- REGISTRO DE JUGADOR ---")

    Nombres = input("Nombres: ").upper()
    Apellidos = input("Apellidos: ").upper()
    try:
        TipoDocumento = input("Tipo de Documento (DNI, CE, Pasaporte): ").upper()
        Documento = input("Número de Documento: ")
        Celular = str(input("Celular: "))
        Sexo = input("Sexo (M/F): ").upper()
        Saldo = float(input("Saldo inicial: "))
        Correo = input("Correo Electrónico: ")
        Pais = input("País: ").upper()
        Ciudad = input("Ciudad: ").upper()
        Direccion = input("Dirección: ").upper()
    except:
        raise ValueError("Error al registrar usuario")

    print("Fecha de Nacimiento")
    Dia = int(input("Dia -> ")) 
    if Dia>31 or Dia<1:
        raise ValueError("Digite un dia valido")
    else:
        Mes = int(input("Mes -> "))
        if Mes in (4, 6, 9, 11) and Dia == 31:
            raise ValueError("Este mes no puede tener 31 dias")
        elif Mes == 2 and Dia in (29, 30, 31):
            raise ValueError("Febrero lo consideramos solo hasta 28 dias, si nacio en el 29 coloque 28 por favor")
        else:
            Anio = int(input("Anio -> "))
            if not 1910<=Anio<=2025:
                raise ValueError("El año debe ser entre 1910 (año de nacimiento de la persona más longeva) hasta la actualidad (2025)")
            elif Anio>2007:
                    raise ValueError("No se puede registrar si no es mayor de edad")
            else:
                Anio = str(Anio)
    
    FechaNacimiento = f"{Dia}/{Mes}/{Anio}"

    DireccionJugador = DireccionPersona(Pais, Ciudad, Direccion)

    CAJugador = CasaDeApuestas(
        Nombres, Apellidos, TipoDocumento, Documento, FechaNacimiento, Sexo,
        Celular, Correo, Saldo, "La Guarida de las Jijas", DireccionJugador
    )

    print("\n >>> Registro completado con éxito.\n")
    return CAJugador

def MenuPrincipal(CAJugador):

    CARuleta = Ruleta()
    CADados = Dados()

    DatosHistorial = LeerExcelApuesta("apuesta.xlsx")
    if DatosHistorial is None:
        return
    
    while True:
        print("""
        ────────────────────────────────────────────────
                     CASA DE APUESTAS
                ~ La Guarida de las Jijas ~
        ────────────────────────────────────────────────
        1. Ver mi perfil
        2. Recargar saldo
        3. Retirar saldo
        4. Jugar Ruleta
        5. Jugar Dados
        6. Ver historial actual
        7. Salir
        8. Reporte Historial Antiguo
        9. Reporte Barras (Ganancia Neta X Juego)
        10. Reporte Pie (Monto Apostado por Juego)
        ────────────────────────────────────────────────
        """)

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            print(CAJugador.InfoJugador())

        elif opcion == "2":
            try:
                print("Presiona -Enter- para recargar")
                monto = float(input("S/. "))
                CAJugador.Recargar(monto)
                print(f"Se recargaron {monto} soles con exito!")
            except:
                print("Monto inválido.")

        elif opcion == "3":
            try:
                monto = float(input("Ingrese el monto a retirar aqui -> "))
                CAJugador.Retirar(monto)
                print(f"Se ha retirado {monto} soles de tu cuenta!")
            except:
                print("Monto inválido.")

        elif opcion == "4":
            RuletaHistorial = CARuleta.JugarRuleta(CAJugador)
            CAJugador.Historial.append(RuletaHistorial)

        elif opcion == "5":
            DadosHistorial = CADados.JugarDados(CAJugador)
            CAJugador.Historial.append(DadosHistorial)

        elif opcion == "6":
            print("\n--- HISTORIAL DE JUEGOS ---")
            if len(CAJugador.Historial) == 0:
                print("Aún no tiene juegos registrados.")
            else:
                for h in CAJugador.Historial:
                    print(h)

        elif opcion == "7":
            print("Gracias por jugar en *La Guarida de las Jijas*. ¡Vuelva pronto!")
            break

        elif opcion == "8":
            MostrarHistorialAntiguo(DatosHistorial)
        
        elif opcion == "9":
            GraficoBarras(DatosHistorial)
        
        elif opcion == "10":
            GraficoPie(DatosHistorial)

        else:
            print("Opción incorrecta. Intente nuevamente.")

if __name__ == "__main__":
    CAJugador = RegistrarJugador()
    MenuPrincipal(CAJugador)