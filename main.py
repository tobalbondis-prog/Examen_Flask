"""
Examen / Evaluación Final - Programación Web (Flask)
Aplicación con un menú principal y dos ejercicios:
  - Ejercicio 1: cálculo de compra de tarros de pintura con descuento por edad.
  - Ejercicio 2: inicio de sesión con dos usuarios registrados (juan y pepe).
"""
from flask import Flask, render_template, request

app = Flask(__name__)

# ----------------------------------------------------------------------
# Constantes
# ----------------------------------------------------------------------
PRECIO_TARRO = 9000

# Usuarios registrados: nombre -> (contraseña, rol)
USUARIOS = {
    "juan": ("admin", "administrador"),
    "pepe": ("user", "usuario"),
}


# ----------------------------------------------------------------------
# Funciones de lógica
# ----------------------------------------------------------------------
def obtener_porcentaje_descuento(edad):
    """Retorna el porcentaje de descuento según la edad."""
    if 18 <= edad <= 30:
        return 15
    if edad > 30:
        return 25
    return 0


def calcular_compra(edad, cantidad):
    """Retorna (total sin descuento, porcentaje, descuento, total a pagar)."""
    total_sin_descuento = cantidad * PRECIO_TARRO
    porcentaje = obtener_porcentaje_descuento(edad)
    descuento = total_sin_descuento * porcentaje / 100
    total_a_pagar = total_sin_descuento - descuento
    return total_sin_descuento, porcentaje, descuento, total_a_pagar


def validar_usuario(nombre, contrasena):
    """Retorna (mensaje, éxito) según las credenciales ingresadas."""
    registro = USUARIOS.get(nombre)
    if registro and registro[0] == contrasena:
        rol = registro[1]
        return f"Bienvenido {rol} {nombre}", True
    return "Usuario o contraseña incorrectos", False


# ----------------------------------------------------------------------
# Rutas
# ----------------------------------------------------------------------
@app.route("/")
def index():
    return render_template("index.html")


@app.route("/ejercicio1", methods=["GET", "POST"])
def ejercicio1():
    resultado = None
    error = None
    datos = {}

    if request.method == "POST":
        datos = {
            "nombre": request.form.get("nombre", "").strip(),
            "edad": request.form.get("edad", "").strip(),
            "cantidad": request.form.get("cantidad", "").strip(),
        }
        try:
            edad = int(datos["edad"])
            cantidad = int(datos["cantidad"])
        except ValueError:
            error = "La edad y la cantidad deben ser números enteros."
        else:
            if datos["nombre"] == "":
                error = "Debes ingresar tu nombre."
            elif edad < 0 or cantidad < 0:
                error = "La edad y la cantidad no pueden ser negativas."
            else:
                total, porcentaje, descuento, total_pagar = calcular_compra(edad, cantidad)
                resultado = {
                    "nombre": datos["nombre"],
                    "total": total,
                    "porcentaje": porcentaje,
                    "descuento": descuento,
                    "total_pagar": total_pagar,
                }

    return render_template("ejercicio1.html", resultado=resultado, error=error, datos=datos)


@app.route("/ejercicio2", methods=["GET", "POST"])
def ejercicio2():
    mensaje = None
    exito = False
    nombre = ""

    if request.method == "POST":
        nombre = request.form.get("nombre", "").strip()
        contrasena = request.form.get("contrasena", "")
        mensaje, exito = validar_usuario(nombre, contrasena)

    return render_template("ejercicio2.html", mensaje=mensaje, exito=exito, nombre=nombre)


@app.errorhandler(404)
def pagina_no_encontrada(e):
    return render_template("error.html"), 404


if __name__ == "__main__":
    app.run(debug=True)
