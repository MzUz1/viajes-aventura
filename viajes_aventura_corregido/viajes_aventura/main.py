from crear_admin import crear_admin
from persistencia.semillas import sembrar
from ux.menu_usuario import menu_principal

if __name__ == "__main__":
    sembrar()       
    crear_admin()    
    menu_principal()
