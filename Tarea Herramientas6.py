# Ejemplo práctico de Polimorfismo en Python
# Emanuel zapata & Jose Miguel Ramírez
# Este programa demuestra el concepto de POLIMORFISMO, que significa que un mismo método
# puede comportarse de distintas maneras dependiendo del objeto que lo utilice.
# En este caso, cada animal hace un sonido diferente, aunque todos tienen el mismo método: hacer_sonido().

class Animal:
    def hacer_sonido(self):
        return "El animal hace un sonido."

class Perro(Animal):
    def hacer_sonido(self):
        return "El perro ladra: ¡Guau guau!"

class Gato(Animal):
    def hacer_sonido(self):
        return "El gato maúlla: ¡Miau!"

class Vaca(Animal):
    def hacer_sonido(self):
        return "La vaca muge: ¡Muuu!"

animales = [Perro(), Gato(), Vaca()]

# Ahora aplicamos el polimorfismo recorriendo la lista.
# En cada iteración se llama al método hacer_sonido(), pero dependiendo del tipo
# de objeto (Perro, Gato o Vaca), el resultado es distinto.
for animal in animales:
    print(animal.hacer_sonido())

# Explicación:
# En este programa se ve claramente el concepto de polimorfismo porque el método hacer_sonido()
# tiene el mismo nombre en todas las clases, pero el comportamiento cambia según el objeto.
# Esto es posible porque las clases hijas (Perro, Gato, Vaca) heredan de la clase padre (Animal),
# pero cada una redefine el método a su manera.
#
# Gracias a eso, se puede recorrer una lista con diferentes tipos de animales sin tener que
# usar condicionales como “if tipo == perro” o “if tipo == gato”. Simplemente se llama al método
# y Python se encarga de ejecutar la versión correcta de cada objeto.
#
