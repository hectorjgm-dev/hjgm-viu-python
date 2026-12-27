# Trabajo final – Python

**Máster en Inteligencia Artificial aplicada a Finanzas – VIU**

**Autor:** Héctor J. Gómez  
**Curso académico:** 2026-2027

## 1. Objetivo

Aplicación de los conocimientos adquiridos durante la asignatura de Python al tratamiento, análisis y visualización de datos financieros.

## 2. Contenido del proyecto

| Archivo | Descripción |
|---|---|
| `Trabajo_final_Ej1.ipynb` | Creación y comprobación de funciones financieras. |
| `Trabajo_final_Ej2.ipynb` | Comparación de rentabilidad y volatilidad de activos financieros. |
| `Trabajo_final_Ej3.ipynb` | Análisis técnico y cruces de medias móviles. |
| `Trabajo_final_Ej4.ipynb` | Análisis de series temporales. |
| `Trabajo_final_Ej5.ipynb` | Web scraping y análisis de componentes del S&P 500. |
| `finanzas_utils.py` | Módulo de funciones financieras. |
| `datos/` | Archivos CSV utilizados en los ejercicios. |

## 3. Entorno de trabajo

El proyecto se ha desarrollado utilizando:

- Visual Studio Code.
- Anaconda.
- Python 3.14.6.
- Jupyter Notebook.
- Git y GitHub.

Principales librerías utilizadas: Pandas, NumPy, Matplotlib, yfinance, Requests y BeautifulSoup.

## 4. Instrucciones de ejecución

1. Descargar o clonar el repositorio.
2. Abrir la carpeta del proyecto en Visual Studio Code.
3. Seleccionar un entorno de Python con las librerías necesarias.
4. Ejecutar las celdas de cada notebook en orden.
5. Mantener la estructura original de archivos y la carpeta `datos/`.

Los ejercicios 2 y 5 requieren conexión a Internet. El ejercicio 2 solicita al usuario dos tickers durante su ejecución.

Si las librerías necesarias no están instaladas, ejecutar desde la terminal:

```bash
python -m pip install -r requirements.txt
```

## 5. Consideraciones

- Se han respetado los periodos y las definiciones establecidos en el enunciado.
- Los resultados numéricos se presentan con cuatro decimales cuando corresponde.
- Los datos obtenidos mediante web scraping pueden variar en función de la fecha de ejecución.
- Los notebooks incluyen comentarios y explicaciones sobre los procedimientos utilizados.