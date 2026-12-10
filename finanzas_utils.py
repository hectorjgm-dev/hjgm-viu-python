# VIU 2026 PYTHON - HJGM
# V1.2026
# 
# -------------------------------------------------

import pandas as pd     # importamos librerias utilizadas

# -------------------------------------------------

def calcular_retorno(precio_final, precio_inicial):     # funcion para calcular el retorno dados precio inicial y final
    if precio_inicial<=0:                               # para el caso de que el precio inicial sea menor o igual que cero
        raise ValueError("El precio inicial debe ser positivo")
        # raise ValueError() seria si no queremos que avise del motivo del value error
   
    retorno = ((precio_final - precio_inicial) / precio_inicial) * 100 #si no hay error en los datos calcula el retorno 
    return retorno                          # devuelve el retorno

# -------------------------------------------------

def calcular_volatilidad(precios):
    retornos = pd.Series(precios)           # Convierte los precios en una serie de Pandas
    retornos = retornos.pct_change() * 100  # Calcula los retornos diarios en %
    volatilidad = retornos.std(ddof=1)      # Desviación estándar muestral (n-1). lo mismo que retornos.std()

    # Método matemático alternativo:
    #   n = retornos.count()
    #   media = retornos.mean()
    #   volatilidad = (((retornos - media)**2).sum() / (n - 1))**0.5

    return volatilidad                      # volatilidad está devuelta en %

# -------------------------------------------------

def categorizar_volatilidad(volatilidad):  # Categorizar la Volatilidad. Dato de entrada en %

    try:
        volatilidad = float(volatilidad) # transforma el dato a float

        if volatilidad < 1:
            categoria = "Baja"
        elif volatilidad <= 2:           #entra aqui solo si no es menor que 1, contien por tanto =1
            categoria = "Media"
        else:                            # resto de volatilidades
            categoria = "Alta"

    except (ValueError, TypeError):     # si no puede transformarlo devuelve el value error
        raise ValueError("La volatilidad debe ser numérica")

    return categoria                    # devuelve el string de categoria
    