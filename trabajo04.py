"""# Importamos pandas
import pandas as pd


data = {
    "nombre": ["Ana", "Luis", "Carlos", "Marta", "Pedro"],
    "edad": [25, 30, 28, 22, 35],
    "altura": [1.65, 1.75, 1.80, 1.60, 1.70], 
    "peso": [60, 85, 90, 50, 80]  
}

df = pd.DataFrame(data)
print("DataFrame inicial:")
print(df)


df["IMC"] = df["peso"] / df["altura"]**2
print("\nDataFrame con IMC:")
print(df)

df_sobrepeso = df[df["IMC"] > 25]
print("\nPersonas con IMC > 25:")
print(df_sobrepeso)




url = "https://people.sc.fsu.edu/~jburkardt/data/csv/grades.csv"

df = pd.read_csv(url)


print("Primeras 5 filas:")
print(df.head(5))  


print("\nÚltimas 5 filas:")
print(df.tail(5))  

print("\nEstadísticas descriptivas:")
print(df.describe())  



print("Valores nulos por columna:")
print(df.isnull().sum())


df["Test1"] = df["Test1"].fillna(0)


df["Test1"] = df["Test1"].astype(int)



df = df.sort_values(by="Final", ascending=False)



print("\nDataFrame final:")
print(df.head(5))"""

