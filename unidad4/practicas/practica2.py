import unittest
def sumar(numero1,numero2):
    return numero1+numero2
class PruebadeSuma(unittest.TestCase):
    def test_suma(self):
        self.assertEqual(sumar(5,4),9)

def restar(numero1,numero2):
    return numero1-numero2
class PruebadeRestar(unittest.TestCase):
    def test_restar(self):
        self.assertEqual(restar(7,5),2)

def  multiiplicar(numero1,numero2):
    return numero1*numero2
class Pruebademultiplicar(unittest.TestCase):
    def test_multiplicar(self):
        self.assertEqual(multiiplicar(7,5),35)

def dividir(numero1,numero2):
    return numero1/numero2
class Pruebadedividir(unittest.TestCase):
    def test_dividir(self):
        self.assertEqual(dividir(10,2),5)