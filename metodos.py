import pulp
import numpy as np
import matplotlib.pyplot as plt

def resolver_problema_lineal(tipo_problema, nombre_x, nombre_y, coef_x, coef_y, restricciones_datos, guardar_grafico=True):
    """
    Resuelve un problema de programación lineal usando el método gráfico.
    
    Args:
        tipo_problema: "1" para maximizar, "2" para minimizar
        nombre_x: nombre de la primera variable
        nombre_y: nombre de la segunda variable
        coef_x: coeficiente de x en la función objetivo
        coef_y: coeficiente de y en la función objetivo
        restricciones_datos: lista de tuplas (a, b, c, signo) para cada restricción
        guardar_grafico: si True, guarda el gráfico como imagen
    
    Returns:
        dict con los resultados del problema
    """
    

    if tipo_problema == "1":
        tipo_pulp = pulp.LpMaximize
        tipo_texto = "Maximizar"
    elif tipo_problema == "2":
        tipo_pulp = pulp.LpMinimize
        tipo_texto = "Minimizar"
    else:
        tipo_pulp = pulp.LpMaximize
        tipo_texto = "Maximizar"
    
    prob = pulp.LpProblem("Problema_Lineal", tipo_pulp)
    

    x = pulp.LpVariable(nombre_x, lowBound=0, cat='Integer')
    y = pulp.LpVariable(nombre_y, lowBound=0, cat='Integer')
    

    prob += coef_x*x + coef_y*y
    

    restricciones = []
    for (a, b, c, signo) in restricciones_datos:
        if signo == "<=":
            prob += a*x + b*y <= c
        elif signo == ">=":
            prob += a*x + b*y >= c
        elif signo == "=":
            prob += a*x + b*y == c
        else:
            continue
        restricciones.append((a, b, c, signo))
    

    prob.solve()
    
    x_opt = x.varValue
    y_opt = y.varValue
    z_opt = pulp.value(prob.objective)

    plt.figure(figsize=(12, 10))
    

    max_x = max(x_opt * 1.2, 50)
    max_y = max(y_opt * 1.2, 50)
    

    for (a, b, c, signo) in restricciones:
        if b != 0:
            x_intercept = c / a if a != 0 else max_x

            y_intercept = c / b if b != 0 else max_y
            max_x = max(max_x, x_intercept * 1.1)
            max_y = max(max_y, y_intercept * 1.1)
    
    x_vals = np.linspace(0, max_x, 400)
    
    y_upper = []
    y_lower = []
    
    for (a, b, c, signo) in restricciones:
        if b != 0:
            y_vals = (c - a * x_vals) / b

            valid_indices = y_vals >= 0
            plt.plot(x_vals[valid_indices], y_vals[valid_indices], label=f"{a}x + {b}y {signo} {c}", linewidth=2)
            
            if signo == "<=":
                y_upper.append(y_vals)
            elif signo == ">=":
                y_lower.append(y_vals)
        else:

            x_const = c / a
            plt.axvline(x=x_const, label=f"{a}x {signo} {c}", linewidth=2)
            if signo == "<=":
                plt.fill_betweenx(np.linspace(0, max_y, 400), 0, x_const, alpha=0.1, color="gray")
            elif signo == ">=":
                plt.fill_betweenx(np.linspace(0, max_y, 400), x_const, max_y, alpha=0.1, color="gray")

    if y_upper:
        y_feasible = np.minimum.reduce(y_upper)
        if y_lower:
            y_feasible = np.maximum.reduce([y_feasible] + y_lower)
        plt.fill_between(x_vals, 0, y_feasible, where=(y_feasible >= 0),
                         alpha=0.2, color='gray', label="Región factible")

    plt.scatter(x_opt, y_opt, color='red', s=150, zorder=5,
                label=f"Óptimo (x={x_opt:.1f}, y={y_opt:.1f}, Z={z_opt:.1f})")
    
    # Límites dinámicos
    plt.xlim(0, max_x)
    plt.ylim(0, max_y)
    plt.xlabel("Variable x", fontsize=12)
    plt.ylabel("Variable y", fontsize=12)
    plt.title("Método gráfico - Región factible", fontsize=14, fontweight='bold')
    plt.legend(bbox_to_anchor=(1.05, 1), loc='upper left')
    plt.grid(True, alpha=0.3)
    plt.axhline(0, color='black', linewidth=0.5)
    plt.axvline(0, color='black', linewidth=0.5)
    
    # Ajustar el layout para que la leyenda no se corte
    plt.tight_layout()
    
    if guardar_grafico:
        plt.savefig("static/resultado.png")
        plt.close()
    else:
        plt.show()
    
    return {
        "x": x_opt,
        "y": y_opt,
        "z": z_opt,
        "tipo_texto": tipo_texto,
        "nombre_x": nombre_x,
        "nombre_y": nombre_y,
        "grafico": "static/resultado.png" if guardar_grafico else None
    }

if __name__ == "__main__":
    opcion = input("Elige 1 para Maximizar o 2 para Minimizar?: ")
    
    if opcion == "1":
        tipo_problema = "1"
    elif opcion == "2":
        tipo_problema = "2"
    else:
        print("Opción no válida. Se usará Maximizar por defecto.")
        tipo_problema = "1"
    
    nombreDeLaPrimeraVariable = input("nombre de la primera variable: ")
    nombreDeLaSegundaVariable = input("nombre de la segunda variable: ")
    
    # Función objetivo
    a = float(input("Coeficiente de x en la FO: "))
    b = float(input("Coeficiente de y en la FO: "))
    
    n = int(input("¿Cuántas restricciones quieres ingresar?: "))
    
    restricciones_datos = []
    
    for i in range(n):
        print(f"\nRestricción {i+1}: forma ax + by (<=, >=, =) c")
        a = float(input("a = "))
        b = float(input("b = "))
        signo = input("Signo (<=, >=, =) : ").strip()
        c = float(input("c = "))
        
        if signo in ["<=", ">=", "="]:
            restricciones_datos.append((a, b, c, signo))
        else:
            print("⚠️ Signo no válido, se ignora esta restricción.")

    resultado = resolver_problema_lineal(
        tipo_problema, 
        nombreDeLaPrimeraVariable, 
        nombreDeLaSegundaVariable, 
        a, b, 
        restricciones_datos, 
        guardar_grafico=False
    )
    
    print(f"Solución óptima: {resultado['nombre_x']} = {resultado['x']}, {resultado['nombre_y']} = {resultado['y']}")
    print(f"Valor óptimo de Z = {resultado['z']}")