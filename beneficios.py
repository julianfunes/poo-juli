from mailAutomation import EmailSender
from usuario import profesor, estudiante

class beneficios():
    def __init__(self, nombre, costo):
        self.nombre = nombre
        self.costo = costo

class cambiarFecha(beneficios):
    def __init__(self, costo=10):
        super().__init__("Cambio de fecha de entrega", costo)

class puntosExtra(beneficios):
    def __init__(self, puntos=1, costo=15):
        super().__init__(f"Puntos extra ({puntos})", costo)
        self.puntos = puntos

class faltaTutorias(beneficios):
    def __init__(self,  costo=20):
        super().__init__(f"Tutoría ({costo} de la falta)", costo)

        try:
                prof_email = "profenachosanchez@gmail.com"  
                prof_pwd = "password"
                estudiante = estudiante(nombre="Juan", apellido="Pérez", coins=50)  # Define un objeto Estudiante
                profesor = profesor(nombre="Carlos", apellido="Gómez")  # Define un objeto Profesor
                
                EmailSender(prof_email, prof_pwd).enviar_mail(
                    destinatario=prof_email,
                    asunto=f"Canje: {self.nombre} - {estudiante.nombre}",
                    mensaje=(
                        f"Profesor {profesor.nombre} {profesor.apellido},\n\n"
                        f"El estudiante {estudiante.nombre} {estudiante.apellido} "
                        f"canjeó '{self.nombre}' por {self.costo} coins.\n"
                        f"Coins restantes del estudiante: {estudiante.coins}"
                    )
                )
        except Exception:
                pass