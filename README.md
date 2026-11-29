# Examen / Evaluación Final – Programación Web con Flask

Aplicación Flask con un menú principal (dos botones) y dos ejercicios:

- **Ejercicio 1 – Cálculo de compras:** recibe nombre, edad y cantidad de tarros de pintura ($9.000 c/u).
  Descuento por edad: 18 a 30 años → 15 %, mayores de 30 → 25 %, menores de 18 → sin descuento.
  Muestra el nombre, el total sin descuento, el descuento y el total a pagar.
- **Ejercicio 2 – Inicio de sesión:** usuarios registrados `juan` / `admin` (administrador) y
  `pepe` / `user` (usuario). Muestra "Bienvenido administrador juan", "Bienvenido usuario pepe"
  o "Usuario o contraseña incorrectos".

## Estructura

```
Examen_Flask/
├── main.py
├── requirements.txt
├── static/css/style.css
└── templates/
    ├── base.html        (plantilla base, carga el CSS)
    ├── index.html       (menú principal)
    ├── ejercicio1.html
    ├── ejercicio2.html
    └── error.html       (página 404)
```

## Cómo ejecutar

```bash
python -m venv venv
venv\Scripts\activate        # Windows
pip install -r requirements.txt
python main.py
```

Abrir http://127.0.0.1:5000
