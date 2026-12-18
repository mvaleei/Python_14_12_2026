

import unittest

def add(a, b):
    return a + b



class Massimo:
    def addm(self, a, b):
        return a + b

def iva(importo,percentuale):
    return importo * percentuale/100

class TestAdd(unittest.TestCase):
    def test_addition(self):
        self.assertEqual(add(6, 3), 10)

    def checkIva(self):
        self.assertEqual(iva(5000,10),100)

    def prova(self):
        m= Massimo()
        self.assertEqual(m.addm(6, 3),9)


t = TestAdd()
    


try:
    #t.test_addition()
    #t.checkIva()
    t.prova()
except:
    print("errore")

