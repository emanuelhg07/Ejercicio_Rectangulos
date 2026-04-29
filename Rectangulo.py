def Calculo_rectangulo(x1, x2 ,y1 ,y2 ,a1 ,a2 ,b1 , b2):
    """Programa que determina si un rectangulo esta dentro de otro rectangulo
    entradas y restricciones
    - todas las entradas deben ser valores enteros positivos
    salidas
    -si primer triangulo esta dentro del segundo o viceversa
    -si ambos son iguales
    -si ninguno esta dentro del otro"""
    if type(x1) != int or x1 <= 0 :
        raise Exception("numero debe ser entero positivo")
    if type(x2)  != int  or x2 <= 0 :
        raise Exception("numero debe ser entero positivo")
    if type(y1)  != int  or y1 <= 0 :
        raise Exception("numero debe ser entero positivo")
    if type(y2)  != int  or y2 <= 0 :
        raise Exception("numero debe ser entero positivo")
    if type(a1)  != int  or a1 <= 0 :
        raise Exception("numero debe ser entero positivo")
    if type(a2)  != int  or a2 <= 0 :
        raise Exception("numero debe ser entero positivo")
    if type(b1)  != int  or b1 <= 0 :
        raise Exception("numero debe ser entero positivo")
    if type(b2)  != int  or b2 <= 0 :
        raise Exception("numero debe ser entero positivo")
    if x1 ==a1 and x2 == a2 and y1 == b1 and y2 ==b2:
        return "ambos rectangulos son iguales"
    if a1 >= x1 and a2 <= x2 and b1 >= y1 and b2 <= y2:
        return "el segundo rectangulo esta dentro del primero"
    if x1 >= a1 and x2 <= a2 and y1 >= b1 and y2 <= b2:
        return "el primer rectangulo esta dentro del segundo"
    return"ninguno esta dentro del otro"

    


def main ():
    """programa principal que calcula los rectangulos"""
    x1= int(input("inglese el valor de x1 del primer rectangulo: "))
    x2= int(input("inglese el valor de x2 del primer rectangulo: "))
    if x1>x2:
        raise Exception("x1 debe ser menor que x2")
    y1= int(input("inglese el valor de y1 del primer rectangulo: "))
    y2= int(input("inglese el valor de y2 del primer rectangulo: "))
    if y1>y2:
        raise Exception("y1 debe ser menor que y2")
    a1= int(input("inglese el valor de x1 del segundo rectangulo: "))
    a2= int(input("inglese el valor de x2 del segundo rectangulo: "))
    if a1>a2:
        raise Exception("x1 debe ser menor que x2")
    b1= int(input("inglese el valor de y1 del segundo rectangulo: "))
    b2= int(input("inglese el valor de y2 del segundo rectangulo: "))
    if b1>b2:
        raise Exception("y1 debe ser menor que y2")
    resultado = Calculo_rectangulo(x1, x2 ,y1 ,y2 ,a1 ,a2 ,b1 , b2)
    print(resultado)
   
main()