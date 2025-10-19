import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np

# 1
df = pd.read_csv('medical_examination.csv')

# 2

# Convertir Altura de CM a M 
M = df['height'] / 100

# Obteniendo el INDICE de Masa Corporal
IMC = df['weight'] / M **2 


# Agregando la columna overweight (1 tiene sobrepeso y 0 no tiene sobrepreso)
df['overweight'] = (IMC > 25).astype(int)

# 3
df['gluc'] = df['gluc'].apply(lambda x: 0 if x==1 else 1)
df['cholesterol'] = df['cholesterol'].apply(lambda x: 0 if x==1 else 1)

# 4
def draw_cat_plot():
    # 5
    df_cat = pd.melt(df , id_vars= ['cardio'] , value_vars= ['cholesterol',
       'gluc', 'smoke', 'alco', 'active','overweight'])


    # 6
    df_cat['total'] = 1
    df_cat = df_cat.groupby(['variable', 'cardio' , 'value'], as_index= False).count()
    

    # 7



    # 8
    #fig = sns.catplot(data = df_cat, x = 'variable', y = 'total' , hue = 'value', kind = 'bar', col = 'cardio').fig
    fig = sns.catplot(x = 'variable',y = 'total', data = df_cat, hue='value',kind='bar',col="cardio").fig


    # 9
    fig.savefig('catplot.png')
    return fig


# 10
def draw_heat_map():
    # 11
# Eliminando los datos incorrectos en las columnas de presion arterial, altura y peso
    df_heat = df[
        (df['ap_lo'] <= df['ap_hi']) &
        (df['height'] >= df['height'].quantile(0.025)) &
        (df['height'] <= df['height'].quantile(0.975)) &
        (df['weight'] >= df['weight'].quantile(0.025)) &
        (df['weight'] <= df['weight'].quantile(0.975)) 
    ]

    # 12
    # Calculando la matriz de correlacion
    corr = df_heat.corr()

    # 13
    # Generando una mascara para el mapa de calor
    mask = np.triu(np.ones_like(corr , dtype= bool))



    # 14
    # Crear el mapa de calor
    fig, ax = plt.subplots()
    #figsize=(12,10)

    # 15
    
    sns.heatmap(corr, mask=mask, annot=True,fmt=".1f", cmap='coolwarm', square=True)
    plt.show()

    # 16
    fig.savefig('heatmap.png')
    return fig
