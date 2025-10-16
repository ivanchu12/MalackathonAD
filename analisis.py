import pandas as pd

def calc_outliers(df, column, factor): #Función utilizada para calcular los outliers
    q1 = df[column].quantile(0.25)
    q3 = df[column].quantile(0.75)
    rq = q3 - q1
    return df[(df[column] < (q1 - factor*rq)) | (df[column] > (q3 + factor*rq))]

def calc_mean(df, column): #Función utilizada para calcular la media
    return df[column].mean()

def calc_std(df, column): #Función utilizada para calcular la desviación típica
    return df[column].std()

def calc_quantile(df, column, q): #Función para calcular cuantiles
    return df[column].quantile(q)

df = pd.read_excel("out.xlsx") #Se lee el dataframe
columns = ['Edad en Ingreso', 'Estancia Días', 'Días UCI'] #Se seleccionan las columnas de las variables de interés
percentiles = [0.25, 0.75]
factores = [1.5, 5, 3]

for i in columns: #Se hace un bucle para mostrar las medias
    print("Media", i, ":", calc_mean(df, i))

for i in columns: #Se hace un bucle para mostrar las desviaciones típicas
    print("Desviacion tipica", i, ":", calc_std(df, i))

for i in columns: #Se hace un bucle para calcular los cuantiles de cada columna
    for j in percentiles:
        print("Percentil", j, i, ":", calc_quantile(df, i, j))

for i in range(len(columns)): #Se hace un bucle para hallar los outliers de cada columna
    out = calc_outliers(df, columns[i], factores[i])[columns[i]].tolist()
    if out:
        print(columns[i],"Factor:", factores[i], "Count:", len(out), "Max:", max(out), "Min:", min(out))
        print(out, "\n")