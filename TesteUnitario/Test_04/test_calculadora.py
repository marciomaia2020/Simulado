from calculadora import soma
from calculadora import subtrair 
from calculadora import multiplicador 
from calculadora import divisor

def test_soma():
    assert soma(2,3) == 5

def test_subtrair():
    assert subtrair(3,3) == 0
    
    
def test_multiplicador():
    assert multiplicador(3,3) == 9
    
def test_divisor():
    assert divisor(3,3) == 1

