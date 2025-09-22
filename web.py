from flask import Flask, render_template, request, redirect, url_for
from metodos import resolver_problema_lineal




app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        try:
            # Obtener datos del formulario con validación
            tipo_problema = request.form.get('tipo_problema')
            nombre_x = request.form.get('nombre_x', 'x').strip()
            nombre_y = request.form.get('nombre_y', 'y').strip()
            
            # Validar campos numéricos
            coef_x_str = request.form.get('coef_x')
            coef_y_str = request.form.get('coef_y')
            num_restricciones_str = request.form.get('num_restricciones')
            
            if not coef_x_str or not coef_y_str or not num_restricciones_str:
                return render_template("index.html", resultado=None, error="Todos los campos son obligatorios")
            
            coef_x = float(coef_x_str)
            coef_y = float(coef_y_str)
            num_restricciones = int(num_restricciones_str)
            
            if not tipo_problema:
                return render_template("index.html", resultado=None, error="Debe seleccionar el tipo de problema")
            
            if num_restricciones < 1 or num_restricciones > 10:
                return render_template("index.html", resultado=None, error="El número de restricciones debe estar entre 1 y 10")
        
            # Preparar datos de restricciones
            restricciones_datos = []
            for i in range(num_restricciones):
                a_str = request.form.get(f'restriccion_{i}_a')
                b_str = request.form.get(f'restriccion_{i}_b')
                signo = request.form.get(f'restriccion_{i}_signo')
                c_str = request.form.get(f'restriccion_{i}_c')
                
                if not a_str or not b_str or not c_str or not signo:
                    return render_template("index.html", resultado=None, error=f"La restricción {i+1} está incompleta")
                
                try:
                    a = float(a_str)
                    b = float(b_str)
                    c = float(c_str)
                except ValueError:
                    return render_template("index.html", resultado=None, error=f"Los valores de la restricción {i+1} deben ser números válidos")
                
                restricciones_datos.append((a, b, c, signo))
            
            # Usar la función de metodos.py para resolver el problema
            resultado = resolver_problema_lineal(
                tipo_problema=tipo_problema,
                nombre_x=nombre_x,
                nombre_y=nombre_y,
                coef_x=coef_x,
                coef_y=coef_y,
                restricciones_datos=restricciones_datos,
                guardar_grafico=True
            )
            
            if resultado["x"] is None or resultado["y"] is None:
                return render_template("index.html", resultado=None, error="No se pudo encontrar una solución factible")
            
            return render_template("index.html", resultado=resultado)
            
        except Exception as e:
            return render_template("index.html", resultado=None, error=f"Error al procesar el problema: {str(e)}")
    
    return render_template("index.html", resultado=None)

if __name__ == "__main__":
    app.run(debug=True)

