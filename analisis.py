import pandas as pd

dt = pd.read_csv("ventas_rentabilidad_ejercicio.csv")

dt["Margen"] = dt["Ganancia"] / dt["Ventas"] * 100

def Auto_analysis1(data, columna1, columna2):
    return (
        data.groupby(pd.cut(data[columna1], bins=5)).agg(
            promedio=(columna2, "mean"),
            cantidad=(columna2, "count")
        )
    )

def Auto_analysis2(data, columna):
    return(
        data.groupby(columna)["Margen"].mean().sort_values()
    )

#¿Cuales descuentos tiene el Margen bajo?

    
dt_desc = Auto_analysis1(dt, "Descuento", "Margen")

"""
Descuento
(-0.0004, 0.08]   -6.623990
(0.08, 0.16]      -6.145031
(0.16, 0.24]      -5.438138
(0.24, 0.32]      -6.813156
(0.32, 0.4]       -3.212214
"""

"""
Descuento
(-0.0004, 0.08]    64
(0.08, 0.16]       52
(0.16, 0.24]       52
(0.24, 0.32]       71
(0.32, 0.4]        61
"""

#¿Cuales son las regiones con Peor Margen?
dt_ganan_reg = Auto_analysis2(dt, "Region")

"""
Region
Este    -4.933081
Norte   -7.444218
Oeste   -5.015761
Sur     -5.425636
"""

#¿Cuales son los Productos con Peor Margen?
dt_perd_prod = Auto_analysis2(dt, "Producto")

"""
Producto
Auriculares   -4.742686
Escritorio    -4.957258
Impresora     -9.843501
Lampara       -3.431240
Laptop        -4.940502
Monitor       -6.476235
Silla         -5.694468
"""

#¿El Costo Unitario Afecta a las Ganancias?

dt_cu_ga = Auto_analysis1(dt, "Costo_Unitario", "Margen")

"""
Costo_Unitario
(25.838, 395.265]     -1.032324
(395.265, 763.22]     -4.933957
(763.22, 1131.175]    -7.668089
(1131.175, 1499.13]   -9.017209
"""

"""
Costo_Unitario
(25.838, 395.265]      76
(395.265, 763.22]      69
(763.22, 1131.175]     82
(1131.175, 1499.13]    73
"""

#¿Que Categoria tiene Peor Margen?

dt_cat = Auto_analysis2(dt, "Categoria")

"""
Categoria
Hogar        -5.430584
Oficina      -5.483960
Tecnologia   -6.133984
"""

"""
El Analisis indica que los KPIs Costos Unitarios, Descuento, Afectan al Margen de Ganancia en Todas las categorias, productos y regiones.
Causando gran perdida de Dinero, por la cual, afecta tambien la Rentabilidad del Negocio en todas las areas y Aun asi mucha
cantidad de dinero invertido, causando mucha perdida por los descuentos e costos unitario. Teniendo en cuenta subir el precio de los Productos
y bajando los Porcentajes % de Descuento.
"""

#Limpieza de Datos
dt.dropna()
dt.drop_duplicates()
dt.drop("Order_ID", axis=1)
dt.drop("Cantidad", axis=1)

dt.to_excel("Tabla_analisada.xlsx")
