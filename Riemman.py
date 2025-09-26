import tkinter as tk # Se uso para crear ventanas y cuadros 
from tkinter import messagebox, simpledialog  #Para mensajes y entradas de texto/numerico
import matplotlib.pyplot as plt #Para graficar funciones y los retangulos 
import numpy as np #Para operaciones matematicas avanzadas 

#Funcion para la entrada de daros al usuario a traves de ventanas emergentes
def entradas():
        ventana=tk.Tk()  #Se crea una ventana oculta de tkinter
        ventana.withdraw()#Se oculta para que solo aparescan los cuadros de dialogo.
        
        #Se solicita los limites de la integracion
        funcion =simpledialog.askstring("Entrada", "Ingresa la funcion")
        if not funcion: #Si el usuario no introduce nada se cancela 
            return None, None, None, None
        #Se solicitan limites de integracion
        a=simpledialog.askfloat("Entrada", "Ingresa el limite inferior")
        b= simpledialog.askfloat("Entrada", "Ingresa el limite superior")
        n= simpledialog.askinteger("Entrada", "Ingresa el numero de subintervalos")
        #Se devuelve el valor asignado
        return funcion, a, b, n


#Funcion que evalua la funcion dada en el valor x
def f(x, funcion):
        return eval(funcion, {"x":x, "np":np}) #eval interpreta el string con funcion aritmetica y
#se incluye np para poder usar funciones de numpy como sin, exp, etc

#Funcion principal del programa 
def main():
        resultado = entradas() #Se guardan los valores de entrada 
        if not resultado: # Si no se ingresa nada se detiene 
            return
         #Se desenpaquetan los valores introducidos 
        funcion, a,b, n = resultado 
        dx=(b-a)/n #Longitud de cada subintervalo
        #Inicializa las sumas 
        left_sum=0
        right_sum=0
        mid_sum=0
        #Listas para guardar los valores a graficar 
        x_grafica=[]
        y_grafica=[]
        #Bucle que recorre cada subintervalo
        for i in range(n):
            xi = a + i * dx  #Extremo izquierdo subintervalo
            xi1 = a + (i + 1) * dx  #Evaluacion derecho
        #suma por el metodo de extremos
            left_sum += f(xi, funcion) * dx
            right_sum += f(xi1, funcion) * dx
        #suma por el metodo de punto medio
            mid = (xi + xi1) / 2
            mid_sum += f(mid, funcion) * dx
        #Se fuarda los puntos medios y valores a graficar 
            x_grafica.append(mid)
            y_grafica.append(f(mid, funcion))
            

#Se imprimen los resultados 
        print(f"Suma izquierda: {left_sum}");
        print(f"Suma derecha: {right_sum}");
        print(f"Suma punto medio:{mid_sum}");

#Se prepara la grafica de la funcion y los retangulos 
        x_valores=np.linspace(a,b,500) #Genera 500 puntos entre a y b
        y_valores = [f(x, funcion) for x in x_valores]#Evalua la funcion en esos puntos 
        plt.plot(x_valores, y_valores, 'b', label="f(x)") #Dibuja la curva de la funcion
        #Dibuja los retangulos en cada subintervalo con el punto kmedio
        for i in range(n):
         xi=a+i *dx
         xi1=a+(i+1)*dx
         plt.bar(x_grafica[i], y_grafica[i], width=dx, align="center", alpha=0.3, edgecolor='green') #Retangulos semitransparentes 
        
        #Configuracion de la grafica 
        plt.title('Suma de Riemman');
        plt.xlabel("x")
        plt.ylabel("f(x)")
        plt.legend()
        plt.grid(True)
        plt.show() #Se muestra la grafica 
        
#Punto de entrada del programa.
if __name__== "__main__":
        main()