import builtins, msvcrt, os, sys, time, random
os.system("")
col = input("Color (verde/ambar/magenta): ").strip().lower()
c, pb, pt = ("\033[95m", 0, 0) if col in ["violeta", "magenta"] else (("\033[93m", 1/120, 1/40) if col in ["ambar", "ámbar"] else ("\033[92m", 1/30, 1/30))
[msvcrt.putwch(x) for x in c]

def _p(t):
    for x in t:
        msvcrt.putwch(x)
        if pb or pt:
            time.sleep(pb if "\u2580" <= x <= "\u259f" else pt)

_i = builtins.input
builtins.print = lambda *a, **k: _p(k.get("sep", " ").join(map(str, a)) + k.get("end", "\n")) and None

def _input_inteligente(s=""):
    txt = str(s)
    _p(txt)
    while msvcrt.kbhit():
        msvcrt.getwch()
    if ":" in txt or "decicion" in txt.lower():
        while True:
            t = msvcrt.getwch()
            if t in "0123456789":
                msvcrt.putwch(t); msvcrt.putwch("\r"); msvcrt.putwch("\n")
                return t
    return _i("")

builtins.input = _input_inteligente
perro_mutante_foto = """
          ░░▒▒▓▓██          
        ░░▒▒▓▓████          
      ░░▒▒▓▓██  ██          
    ░░▒▒▓▓████  ██  ░░      
  ░░▒▒▓▓██████  ██░░▒▒      
░░▒▒▓▓████████████▒▒▓▓      
▒▒▓▓██░░██░░██░░██▓▓██      
▓▓████  ██  ██  ██████      
██████░░██░░██░░██████      
██████████████████████      
  ▓▓██████████████████      
  ▒▒▓▓██████████████        
  ░░▒▒▓▓██████████          
      ░░▒▒▓▓██████          
        ░░▒▒▓▓████    ░░    
        ▒▒▓▓██████  ░░▒▒    
        ▓▓████████░░▒▒▓▓    
        ████████████▓▓██    
        ████████████████    
        ▓▓████████████      
        ▒▒▓▓████████        
        ░░▒▒▓▓████          
        ▒▒▓▓██  ██          
        ▓▓████  ██          
        ██  ██  ██          
        ██  ██  ██          
      ░░██░░██░░██          
      ▒▒▓▓▒▒▓▓▒▒▓▓          
"""
glitch_foto = """
      ░▒▒▒▒▒░    ░░▒▒░░          
    ░▒▓▓███▓▓▒░ ░▒▓██▓▒░         
   ▒▓███░░░███▓▒▓▓██░██▓▒        
   ▒▓██░███░██▓▓█░░███░█▓        
   ░▒▓███████▓▒▒▓▓████▓▒░   ░░   
    ░▒▓██░██▓▒░░▒▓▓██▓▓▒░  ░▒▓▒  
  ░░░░▒▓▓███▓▓▒░░░▒▓▓▒░░░░▒▓██▓  
░▒▓▓▓▓█████████▓▓▓▓▒░░░▒▒▓▓███▓▒ 
▓███▓▓███▓▓████▓▓▒░  ░▒▓▓██████▓░
   ░▒▓▓███▓░ ▒███▒ ░▓███▓▓▒░     
  ▒▓▓███▓░  ▒███▒  ░▓███▓▓▒░▒▒░░ 
 ░▒▓███▓░   ▒███▒   ░▓███▓▒▓██▓▒ 
    ▒▓██░██░   ▒███▒   ░██░██▓▒  
  ░▒▓█░ ░█▒  ░▓███▓░  ▒█░ ░█▓▒░  
            ▒██░██▒   ░░▒▒▓▓▒    
          ░▓█▓ ▓█▓░  ░▒▓██▓▒     
         ▒██▒   ▒██▒  ░▒▓▒░      
        ░▓██░   ░▓██░            
        ▒███░   ░▒███▒           
"""
punto_rojo_foto = """                                                                                  
                                                                                  
                                                                                  
                                       ▒▒▒▒                                       
                                       ▒▒▒▒                                       
                                       ▒▒▒▒                                       
                                       ▒▒▒▒                                       
                              ░▒▒▒▒▒   ▒▒▒▒   ▒▒▒▒▒░                              
                          ░▒▒▒▒▒▒▒▒▒   ▒▒▒▒   ▒▒▒▒▒▒▒▒▒░                          
                        ▒▒▒▒▒▒▒▒░      ▒▒▒▒      ░▒▒▒▒▒▒▒▒░                       
                      ▒▒▒▒▒▒▒          ▒▒▒▒          ▒▒▒▒▒▒▒                      
                     ▒▒▒▒▒▒         ▒▒▒▒▒▒▒▒▒▒         ▒▒▒▒▒▒░                    
                                 ▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒░                                 
        ▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒░░        
        ▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒░        
                                 ▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒                                 
                    ░▒▒▒▒▒▒         ▒▒▒▒▒▒▒▒▒▒         ▒▒▒▒▒▒░                    
                      ▒▒▒▒▒▒▒          ▒▒▒░          ▒▒▒▒▒▒▒                      
                        ▒▒▒▒▒▒▒▒░      ▒▒▒▒       ▒▒▒▒▒▒▒▒░                       
                          ░▒▒▒▒▒▒▒▒▒   ▒▒▒▒   ▒▒▒▒▒▒▒▒▒░                          
                              ▒▒▒▒▒▒   ▒▒▒▒   ▒▒▒▒▒░                              
                                       ▒▒▒▒                                       
                                       ▒▒▒▒                                       
                                       ▒▒▒▒                                       
                                       ▒▒▒▒  """

vampiro_foto = """
░░░░░░░░░░░░░░░░░░▒▒▒░░░▒▒▒▒░░░░░░░░░
░░░░░░░░░▒▒▒▒▒▒▒▒▒▒▒▒░░░░▒▒▒▒▒▒░░░░░░
░░░░░░▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒░░░░
░░░░▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒░░░
░░░░▒▒▒▒██▒▒▒▒▒███████▒▒▒▒▒▓█▒▒▒▒▒░░░
░░░░▒▒▒███████▓▓▓████▓▓███████▒▒▒░░░░
░▒▓█████████▓▒▒▒▒███▒▒▒▒▒█████████▓▒░
░░░▒▓▓▓██████▓▓███████▓▓██████▓▓█▓░░░
░░░░░▒▒▒▓█████▓▓▒▒▒▒▒▒▓█████▓▒▒▒░░░░░
▒▒▒▒▒▒▒▒▒▒▒▓████▓▓▓▓▓████▓▒▒▒▒▒▒▒▒▒▒▒
░░░░░░░░▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒░░░░░░░░
░░░░░░░░░░░▒▓▒▓▒▒░▒░▒▒▒▓▓▒░░░░░░░░░░░
░░░░░░░░░░▒▓▒▓▓▓▓▒▒▒▓▓▓▓▒▓▒░░░░░░░░░░
░░░░░░░░░▓█▓▒▓▓▓▓▓▓▓▓▓▓▓▒▓▓▓░░░░░░░░░
░░░░░░░░▒▓▓▓▒▓▓▓▓▓▒▓▓▓▓▓▒▒▒▒▒░░░░░░░░
░░░░░░░░▒▓▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒░░░░░░░░
░░░░░░░▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒░░░░░░
░░░░░▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒░░░░░
░░░▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒░░░
░░░░░░░░▒▒▒▒▒▒▒▒▒▒░▒▒▒▒▒▒▒▒▒▒░░░░░░░░
"""
hombre_lobo_fase_1_foto = """
           ░▒░     ░▒░           
          ░▒▓▓▒▒▒▒▒▓▓▒░          
          ▒▓█████████▓▒          
          ▒▓██░███░██▓▒          
          ░▒▓███████▓▒░          
           ░▒▓██░██▓▒░           
         ░░░░▒▓▓███▓▓▒░░░░       
       ░▒▓▓▓▓█████████▓▓▓▓▒░     
      ░▒▓▓████▓▓███▓▓████▓▓▒░    
     ░▒▓▓███▓░ ▒███▒ ░▓███▓▓▒░   
     ▒▓▓███▓░  ▒███▒  ░▓███▓▓▒   
    ░▒▓███▓░   ▒███▒   ░▓███▓▒░  
    ▒▓██░██░   ▒███▒   ░██░██▓▒  
    ▒▓█░ ░█▒  ░▓███▓░  ▒█░ ░█▓▒  
              ▒██░██▒            
             ░▓█▓ ▓█▓░           
             ▒██▒ ▒██▒           
            ░▓██░ ░██▓░          
            ▒███░ ░███▒          
"""
hombre_lobo_fase_2_foto = """
          ░▒░       ░▒░           
         ░▒▓▒░     ░▒▓▒░          
        ░▒▓▓▓███████▓▓▓▒░         
       ░▒▓▓████░░█████▓▓▒░        
      ░▒▓▓█████░███████▓▓▓▓▒░     
      ▒▓▓███████████████████▓▒    
     ░▒▓▓████████████░░░░░██▓▒    
    ░▒▓▓█████████████▓▓▓▓▓▓▓▒░    
   ░▒▓▓██████▓▓███████▓▓████▓░    
  ░▒▓▓█████▓░  ▒███████▒░▓███▓░   
  ▒▓▓████▓░    ░▓█████▓░  ░▓██▓▒  
 ░▒▓████▓░      ▒█████▒    ░▓██▓░ 
 ▒▓██░░██░      ▓██░██▓     ░██░█▒
 ▒▓█░  ░█▒     ░▓██░██▓░   ░▒▓▒░░ 
               ▒██▓ ▓██▒  ░▒▓▓▒   
              ░▓██░ ░██▓░░▒▓▓▒    
              ░▒▓█░ ░█▓▒░▒▓▓▒     
              ▒███░ ░███▓▓▒░      
          
"""
gato_mutante_foto = """
          ░▒░       ░▒░          
         ░▒▓▒░     ░▒▓▒░         
        ░▒▓▓▓▒░   ░▒▓▓▓▒░        
        ▒▓▓███████████▓▓▒        
        ▒▓██░░█████░░██▓▒        
        ▒▓██░█░███░█░██▓▒        
        ░▒▓▓████░████▓▓▒░        
     ░░░░▒▓▓█████████▓▓▒░░░░     
   ░▒▓▓▓▓███████████████▓▓▓▓▒░   
  ░▒▓▓█████████████████████▓▓▒░  
 ░▒▓▓█████▓▓█████████▓▓█████▓▓▒░ 
 ▒▓▓████▓░  ▒███████▒  ░▓████▓▓▒ 
 ▒▓▓███▓░   ░▓█████▓░   ░▓███▓▓▒ 
 ░▒▓▓██▓░    ▒█████▒    ░▓██▓▓▒░ 
  ░▒▓▓█▓░    ░▓███▓░    ░▓█▓▓▒░  
   ░▒▓▓░     ▒█████▒     ░▓▓▒░   
             ▓██░██▓             
            ░▓██░██▓░            
            ▒██▓ ▓██▒            
           ░▓██░ ░██▓░           
           ▒███░ ░███▒           
"""
esqueleto_mutante_foto = """
           ░▒▒▒▒▒░         ░░       
          ░▒▓▓▓▓▓▒░       ░▒▒░      
          ▒▓█░░██▓▒      ░▒▓▓▒      
          ▒▓▓████▓▒     ░▒▓██▒      
       ░░░░▒▓▓██▓▓▒░░░░░▒▓██▓░      
     ░▒▓▓▓▓████████████▓▓███▒       
    ░▒▓▓██▓▓▒██████▓▓██████▓░       
   ░▒▓▓██▓░ ░▓████▓░ ░▒▓███▒        
   ▒▓▓██▓░  ▒▓░██░▓▒   ░▓██▓░       
  ░▒▓██▓░   ░▒████▒░    ▒██▓▒       
  ▒▓██▓░    ▒▓░██░▓▒    ░▓██▓░      
  ▒▓██▒     ░▒████▒░     ▒██▓▒      
  ░▒▓█▒      ░▒██▒░      ▒██▓▒      
             ▒▓██▓▒      ░▓██▓░     
            ░▓█░░█▓░      ▒██▓▒     
            ▒██░ ░██▒     ░▓██▒     
           ░▓█▓░ ░▓█▓░     ▒▓▒      
           ▒██▒   ▒██▒      ░       
         
"""
zombie_foto = """
       ░▒▒▒▒░             
      ░▒▓▓▓▓▒░            
      ▒▓▓██▓▓▒            
      ▒▓░██░▓▒            
      ░▒▓▓▓▓▒░            
       ░▒▓▓▒░             
     ░▒▓▓██▓▓▒▒▒▒▒▒░      
    ░▒▓▓████▓▓▓▓▓▓▓▒░     
    ▒▓▓██████▓▓▓▓▓▓▓▒     
    ▒▓▓██████▒░░░░░░      
    ░▒▓▓████▓░            
     ▒▓▓████▒             
     ▒▓██▒▒██▓            
    ░▓██▒  ░▓██░          
    ▒██▓    ▒██▓          
   ░██▓░    ░▓██░         
"""
gato_foto_de_perfil = """
      ░▒░             
     ░▒▓▒░            
    ░▒▓▓▓▒░           
   ░▒▓▓██▓▒░          
   ▒▓▓████▓▒░         
  ░▓▓██████▓▒░        
  ▒▓███░████▓▒░       
  ▓████▓█████▓▒░░     
  ▓███████████▓▓▒░    
  ▒█████████████▓▒    
  ░▓████████████▒░    
   ▒▓█████████▓▒░     
   ░▒▓███████▓▒░      
    ░▒▓█████▓▒░       
    ▒▓██████▓▒        
   ░▓████████▓░       
   ▒██████████▒       
  ░▓██████████▓░      
  ▒████████████▒      """
slime_foto = """
          ░▒▒▒▒░          
        ░▒▓▓▓▓▓▓▒░        
      ░▒▓▓░░░░▓▓▓▓▒░      
     ░▒▓░░    ░░▓▓▓▒░     
    ░▒▓▓░      ░▓▓▓▓▒░    
   ░▒▓▓▓▓░░░░░░▓▓▓▓▓▓▒░   
  ░▒▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▒░  
  ▒▓▓▓▓██▓▓▓▓▓▓▓▓██▓▓▓▓▒  
 ░▒▓▓▓▓██▓▓▓▓▓▓▓▓██▓▓▓▓▒░ 
 ▒▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▒ 
 ▒▓▓▓▓▓▓▓████████▓▓▓▓▓▓▓▒ 
░▒▓▓▓▓▓▓██████████▓▓▓▓▓▓▒░
▒▓▓▓▓▓▓████████████▓▓▓▓▓▓▒
▓████████████████████████▓
██████████████████████████
"""
perro_foto_de_perfil = """
          ░░░░
         ░▒▓▓▒░
        ░▒▓██▓▒░
       ░▒▓████▓▒░   ░░
      ░▒▓██████▓▒░░▒▓▓▒░
     ░▒▓████████▓▒▒▓██▓▒░
     ▒▓██████████▓▓████▓▒
     ▓█████████████░░███▓
     ▓██████████████████▓
     ▒▓█████████████████▓
      ░▒▓██████████████▓▒
       ░▒▓████████████▓▒░
        ░▒▓██████████▓▒░
       ░▒▓████████████▓▒░
      ░▒▓██████████████▓▒░
     ░▒▓████████████████▓▒░
    ░▒▓██████████████████▓▒░      ░░
    ▒▓████████████████████▓▒     ░▒▒░
    ▓██████████████████████▓    ░▒▓▓▒░
    ▓██████████████████████▓   ░▒▓██▓▒░
    ▒▓████████████████████▓▒  ░▒▓██▓▒░
     ░▒▓██████████████████▓▒ ░▒▓██▓▒░
      ░▒▓████▓▒░░░░▒▓████▓▒▒▓██▓▒░
       ░▒▓██▓▒░    ░▒▓██▓▒▓██▓▒░
       ░▒▓██▓▒░    ░▒▓██▓██▓▒░
       ▒▓████▓▒    ▒▓████▓▒░
"""

print ("vos eres un perro  tu objetivo   |   conseguir todas las estrellas")
print("porque te enfrentas al primer enemigo")
print("""the 
 ▄████▄  ▄▄▄     ▄▄▄█████▓
 ▒██▀ ▀█ ▒████▄   ▓  ██▒ ▓▒
 ▒▓█    ▄▒██  ▀█▄ ▒ ▓██░ ▒░
▒▒▓▓▄ ▄██░██▄▄▄▄██░ ▓██▓ ░ 
░▒ ▓███▀ ▒▓█   ▓██  ▒██▒ ░ 
░░ ░▒ ▒  ░▒▒   ▓▒█  ▒ ░░   
   ░  ▒  ░ ░   ▒▒     ░    
 ░         ░   ▒    ░      
 ░ ░           ░           
""")
input("toca enter para seguir")
print("/gato/hola soy el gato y yo soy la practica")
print(gato_foto_de_perfil)
input("toca enter para seguir")
print("/perro/no se nos vivimos peleando")
print(perro_foto_de_perfil)
input("toca enter para seguir")
print("pelea 1 ")
vida_enemigo = 200
vida_jugador = 4000
while vida_enemigo > 0 and vida_jugador > 0:
    print("tenes tres opciones de ataque: 1 = morder,  2 = auyentar, 3 =escapar")
    eleccion = int(input("1 2 o 3:"))
    vida_jugador = vida_jugador-random.randint(0, 60)
    if eleccion == 1:
       vida_enemigo = vida_enemigo-random.randint(10, 40)
    if eleccion == 2:
        vida_enemigo = vida_enemigo-random.randint(20, 30)
    if eleccion == 3:
        print("escapaste del enemigo")
        print("perdiste")
        input("ya perdiste toca enter para salir")
        exit()
    print("vida enemigo = ", vida_enemigo)
    print("vida jugador = ", vida_jugador)
if vida_enemigo <= 0:
    print("ganaste")
elif vida_jugador <= 0:
    print("perdiste")
    input("toca enter para salir")
    exit()
input("toca enter para seguir")
print("""the
   ██████   ██▓    ██▓ ███▄ ▄███▓ ▓█████
▒██    ▒  ▓██▒   ▒▓██▒▓██▒▀█▀ ██▒ ▓█   ▀
░ ▓██▄    ▒██░   ▒▒██▒▓██    ▓██░ ▒███  
  ▒   ██▒ ▒██░   ░░██░▒██    ▒██  ▒▓█  ▄
▒██████▒▒▒░██████░░██░▒██▒   ░██▒▒░▒████
▒ ▒▓▒ ▒ ░░░ ▒░▓   ░▓  ░ ▒░   ░  ░░░░ ▒░ 
░ ░▒  ░ ░░░ ░ ▒  ░ ▒ ░░  ░      ░░ ░ ░  
░  ░  ░     ░ ░  ░ ▒ ░░      ░       ░  
      ░  ░    ░    ░         ░   ░   ░  
""")
vida_enemigo = 2000
ladrilo_super_sonico = 35
print(slime_foto)
print("/gato/ahora te enfrentas a mi amigo the slime")
input("toca enter para seguir")
print("/slime/blablublablabliblubla")
input("toca enter para seguir")
print("/perro/ que carajo dice este moco")
input("toca enter para seguir")
print("/relatador/ the slime vs el perro")
print("pelea 2")
while vida_enemigo > 0 and vida_jugador > 0:
    print("tenes tres opciones de ataque: 0 = salir 1 = morder,  2 = auyentar, 3 =laudrilo super sonico ")
    eleccion = int(input("1 2 o 3:"))
    vida_jugador = vida_jugador-random.randint(-10, 23)
    if eleccion == 1:
       vida_enemigo = vida_enemigo-random.randint(10, 40)
    if eleccion == 2:
        vida_enemigo = vida_enemigo-random.randint(20, 30)
    if eleccion == 3:
        if ladrilo_super_sonico > 1:
            vida_enemigo = vida_enemigo-random.randint(150, 200)
            ladrilo_super_sonico = ladrilo_super_sonico - 1
            print("te quedan ",ladrilo_super_sonico," ladrilos super sonicos")
    if eleccion == 0:
        print("escapaste del enemigo")
        print("perdiste")
        input("ya perdiste toca enter para salir")
        exit()
    print("vida enemigo = ", vida_enemigo)
    print("vida jugador = ", vida_jugador)
if vida_enemigo <= 0:
    print("ganaste")
elif vida_jugador <= 0:
    print("perdiste")
    input("toca enter para salir")
    exit()
input("toca enter para seguir")
print("""the
▒███████▒ ▒█████   ███▄ ▄███▓ ▄▄▄▄     ██▓ ▓█████
▒ ▒ ▒ ▄▀░▒██▒  ██▒▓██▒▀█▀ ██▒▓█████▄ ▒▓██▒ ▓█   ▀
░ ▒ ▄▀▒░ ▒██░  ██▒▓██    ▓██░▒██▒ ▄██▒▒██▒ ▒███  
  ▄▀▒   ░▒██   ██░▒██    ▒██ ▒██░█▀  ░░██░ ▒▓█  ▄
▒███████▒░ ████▓▒░▒██▒   ░██▒░▓█  ▀█▓░░██░▒░▒████
░▒▒ ▓░▒░▒░ ▒░▒░▒░ ░ ▒░   ░  ░░▒▓███▀▒ ░▓  ░░░ ▒░ 
 ░▒ ▒ ░ ▒  ░ ▒ ▒░ ░  ░      ░▒░▒   ░ ░ ▒ ░░ ░ ░  
░ ░ ░ ░ ░░ ░ ░ ▒  ░      ░    ░    ░ ░ ▒ ░    ░  
  ░ ░        ░ ░         ░    ░        ░  ░   ░  
""")
print(zombie_foto)
print("/slime/blablubleblabliblu")
input("toca enter para seguir")
print("/traductor/blablubleblabliblu significa traje a mi amigo mas tonto un zombie" )
input("toca enter para seguir")
print("/pensamiento de el perro/me parece que lo conosco de el minecraft son esos que dicen #bues bues#")
input("toca enter para seguir")
print("/perro/ ya se son muertos vivientes que me van a matar nooo")
input("toca enter para seguir")
print("/relatador/perro vs zombie #clink clink clink#")
input("toca enter para seguir")
print("pelea 3")
vida_enemigo = 600
while vida_enemigo > 0 and vida_jugador > 0:
    print("tenes tres opciones de ataque: 0 = salir 1 = morder,  2 = auyentar, 3 =laudrilo super sonico ")
    eleccion = int(input("0, 1 2 o 3:"))
    vida_jugador = vida_jugador-random.randint(0, 100)
    if eleccion == 1:
       vida_enemigo = vida_enemigo-random.randint(-10,60)
    if eleccion == 2:
        vida_enemigo = vida_enemigo-random.randint(0, 10)
    if eleccion == 3:
        if ladrilo_super_sonico > 1:
            vida_enemigo = vida_enemigo-random.randint(150, 200)
            ladrilo_super_sonico = ladrilo_super_sonico - 1
            print("te quedan ",ladrilo_super_sonico," ladrilos super sonicos")
    if eleccion == 0:
        print("escapaste del enemigo")
        print("perdiste")
        input("ya perdiste toca enter para salir")
        exit()
    print("vida enemigo = ", vida_enemigo)
    print("vida jugador = ", vida_jugador)
if vida_enemigo <= 0:
    print("ganaste")
elif vida_jugador <= 0:
    print("perdiste")
    input("toca enter para salir")
    exit()
input("toca enter para seguir")
print("ganaste conseguiste todas las estrellas")
input("toca enter para seguir")
print("que esta pasando hay un apocalipcis unn  montonaso de mounstros vinieron para ya saben cuantos 27")
input("toca enter para seguir")
print("vos eres el que  va a salvar esto ") 
input("toca enter para seguir")
print("""the
 ███▄ ▄███▓ █    ██ ▄▄▄█████▓ ▄▄▄      ███▄    █ ▄▄▄█████▓      ▄████▄  ▄▄▄     ▄▄▄█████▓
▓██▒▀█▀ ██▒ ██  ▓██▒▓  ██▒ ▓▒▒████▄    ██ ▀█   █ ▓  ██▒ ▓▒     ▒██▀ ▀█ ▒████▄   ▓  ██▒ ▓▒
▓██    ▓██░▓██  ▒██░▒ ▓██░ ▒░▒██  ▀█▄ ▓██  ▀█ ██▒▒ ▓██░ ▒░     ▒▓█    ▄▒██  ▀█▄ ▒ ▓██░ ▒░
▒██    ▒██ ▓▓█  ░██░░ ▓██▓ ░ ░██▄▄▄▄██▓██▒  ▐▌██▒░ ▓██▓ ░     ▒▒▓▓▄ ▄██░██▄▄▄▄██░ ▓██▓ ░ 
▒██▒   ░██▒▒▒█████▓   ▒██▒ ░ ▒▓█   ▓██▒██░   ▓██░  ▒██▒ ░     ░▒ ▓███▀ ▒▓█   ▓██  ▒██▒ ░ 
░ ▒░   ░  ░░▒▓▒ ▒ ▒   ▒ ░░   ░▒▒   ▓▒█░ ▒░   ▒ ▒   ▒ ░░       ░░ ░▒ ▒  ░▒▒   ▓▒█  ▒ ░░   
░  ░      ░░░▒░ ░ ░     ░    ░ ░   ▒▒ ░ ░░   ░ ▒░    ░           ░  ▒  ░ ░   ▒▒     ░    
░      ░    ░░░ ░ ░   ░        ░   ▒     ░   ░ ░   ░           ░         ░   ▒    ░      
       ░      ░                    ░           ░               ░ ░           ░           
 
""")
print(gato_mutante_foto)
print("/mutant cat/mauuuu mauuu meuuu mauuu meuuuuu")
input("toca enter para seguir")
print("/perro/ uf upa no se que hacer bueno a pelear")
input("toca enter para seguir")
print("/relatador/perro vs mutant cat")
input("toca enter para seguir")
print("pelea 4")
vida_enemigo = 1000
while vida_enemigo > 0 and vida_jugador > 0:
    print("tenes tres opciones de ataque: 0 = salir, 1 = morder,  2 = auyentar, 3 =laudrilo super sonico ")
    eleccion = int(input("0, 1 2 o 3:"))
    vida_jugador = vida_jugador-random.randint(0, 130)
    if eleccion == 1:
       vida_enemigo = vida_enemigo-random.randint(-20,10)
    if eleccion == 2:
        vida_enemigo = vida_enemigo-random.randint(0, 50)
    if eleccion == 3:
        if ladrilo_super_sonico > 1:
            vida_enemigo = vida_enemigo-random.randint(150, 300)
            ladrilo_super_sonico = ladrilo_super_sonico - 1
            print("te quedan ",ladrilo_super_sonico," ladrilos super sonicos")
    if eleccion == 0:
        print("escapaste del enemigo")
        print("perdiste")
        input("ya perdiste toca enter para salir")
        exit()

    print("vida enemigo = ", vida_enemigo)
    print("vida jugador = ", vida_jugador)
if vida_enemigo <= 0:
    print("ganaste")
elif vida_jugador <= 0:
    print("perdiste")
    input("toca enter para salir")
    exit()
input("toca enter para seguir")
eleccion = int(input("1 = curar 1 o 2 =curar 2 :curar 1 es de 0 a 5000 de vida te arriesgas mientras que el curar 2 es de 1500 a 2500 de vida y curar 3 te arriesgas muchisimo 10 mil a -5000"))
if eleccion == 1:
    vida_curada = random.randint(0, 5000)
if eleccion == 2:
    vida_curada = random.randint(1500, 2500)
if eleccion == 3:
    vida_curada = random.randint(-5000, 10000)
vida_jugador = vida_jugador + vida_curada
print("te curaste ",vida_curada," de vida")
print("""the
• ▌ ▄ ·. ▄• ▄▌▄▄▄▄▄ ▄▄▄·  ▐ ▄ ▄▄▄▄▄  .▄▄ · ▄ •▄ ▄▄▄ .▄▄▌  ▄▄▄ .▄▄▄▄▄       ▐ ▄ 
·██ ▐███▪█▪██▌•██  ▐█ ▀█ •█▌▐█•██    ▐█ ▀. █▌▄▌▪▀▄.▀·██•  ▀▄.▀·•██   ▄█▀▄ •█▌▐█
▐█ ▌▐▌▐█·█▌▐█▌ ▐█.▪▄█▀▀█ ▐█▐▐▌ ▐█.▪  ▄▀▀▀█▄▐▀▀▄·▐▀▀▪▄██ ▪ ▐▀▀▪▄ ▐█.▪▐█▌.▐▌▐█▐▐▌
██ ██▌▐█▌▐█▄█▌ ▐█▌·▐█▪ ▐▌██▐█▌ ▐█▌·  ▐█▄▪▐█▐█.█▌▐█▄▄▌▐█▌ ▄▐█▄▄▌ ▐█▌·▐█▌.▐▌██▐█▌
▀▀  █▪▀▀▀ ▀▀▀  ▀▀▀  ▀  ▀ ▀▀ █▪ ▀▀▀    ▀▀▀▀ ·▀  ▀ ▀▀▀ .▀▀▀  ▀▀▀  ▀▀▀  ▀█▄▀▪▀▀ █▪
""")
print(esqueleto_mutante_foto)
print("/mutant skeleton/flic flic")
input("toca enter para seguir")
print("/perro/ y dispara como minecraft xd jejeje")
input("toca enter para seguir")
print("/relatador/perro vs mutant skeleton")
input("toca enter para seguir")
print("pelea 5")
vida_enemigo = 10000
while vida_enemigo > 0 and vida_jugador > 0:
    print("tenes tres opciones de ataque: 0 = salir, 1 = morder,  2 = auyentar, 3 =laudrilo super sonico ")
    eleccion = int(input("0, 1 2 o 3:"))
    vida_jugador = vida_jugador-random.randint(0, 2000)
    if eleccion == 1:
       vida_enemigo = vida_enemigo-random.randint(500,7000)
    if eleccion == 2:
        vida_enemigo = vida_enemigo-random.randint(700, 1500)
    if eleccion == 3:
        if ladrilo_super_sonico > 1:
            vida_enemigo = vida_enemigo-random.randint(5000, 10000)
            ladrilo_super_sonico = ladrilo_super_sonico - 1
            print("te quedan ",ladrilo_super_sonico," ladrilos super sonicos")
    if eleccion == 0:
        print("escapaste del enemigo")
        print("perdiste")
        input("ya perdiste toca enter para salir")
        exit()
    print("vida enemigo = ", vida_enemigo)
    print("vida jugador = ", vida_jugador)
if vida_enemigo <= 0:
    print("ganaste")
elif vida_jugador <= 0:
    print("perdiste")
    input("toca enter para salir")
    exit()
input("toca enter para seguir")
eleccion = int(input("1 = curar 1 o 2 =curar 2 :curar 1 es de 0 a 5000 de vida te arriesgas mientras que el curar 2 es de 1500 a 2500 de vida"))
if eleccion == 1:
    vida_curada = random.randint(0, 5000)
if eleccion == 2:
    vida_curada = random.randint(1500, 2500)
vida_jugador = vida_jugador + vida_curada
print("te curaste ",vida_curada," de vida")
print("""the
█     █░ ▒█████    ██▓    ▒ ████▒ ███▄ ▄███▓ ▄▄▄      ███▄    █ 
▓█░ █ ░█░▒██▒  ██▒ ▓██▒   ▒▓██    ▓██▒▀█▀ ██▒▒████▄    ██ ▀█   █ 
▒█░ █ ░█ ▒██░  ██▒ ▒██░   ░▒████  ▓██    ▓██░▒██  ▀█▄ ▓██  ▀█ ██▒
░█░ █ ░█ ▒██   ██░ ▒██░   ░░▓█▒   ▒██    ▒██ ░██▄▄▄▄██▓██▒  ▐▌██▒
░░██▒██▓ ░ ████▓▒░▒░██████ ░▒█░   ▒██▒   ░██▒▒▓█   ▓██▒██░   ▓██░
░ ▓░▒ ▒  ░ ▒░▒░▒░ ░░ ▒░▓    ▒ ░   ░ ▒░   ░  ░░▒▒   ▓▒█░ ▒░   ▒ ▒ 
  ▒ ░ ░    ░ ▒ ▒░ ░░ ░ ▒    ░     ░  ░      ░░ ░   ▒▒ ░ ░░   ░ ▒░
  ░   ░  ░ ░ ░ ▒     ░ ░    ░ ░   ░      ░     ░   ▒     ░   ░ ░ 
    ░        ░ ░  ░    ░                 ░         ░           ░ 
""")
print(hombre_lobo_fase_1_foto)
print("/wolfman/auuuu auuuuu auuuu que pasa che no se que pasa")
input("toca enter para seguir")
print("/wolfman/ que pasa me convierto en auuu auuuu auuu auuuu auuu auuu auu")
print(hombre_lobo_fase_2_foto)
input("toca enter para seguir")
print("/perrro/este hombre parece que se conbierte en lobo digo hombre lobo hombre lobo wolfman nooo")
input("toca enter para seguir")
print("/relatador/perro vs wolfman")
input("toca enter para seguir")
print("pelea 6")
vida_enemigo = 30000
while vida_enemigo > 0 and vida_jugador > 0:
    print("tenes tres opciones de ataque: 0 = salir, 1 = morder,  2 = auyentar, 3 =laudrilo super sonico ")
    eleccion = int(input("0, 1 2 o 3:"))
    vida_jugador = vida_jugador-random.randint(0, 1200)
    if eleccion == 1:
       vida_enemigo = vida_enemigo-random.randint(500,7000)
    if eleccion == 2:
        vida_enemigo = vida_enemigo-random.randint(700, 1500)
    if eleccion == 3:
        if ladrilo_super_sonico > 0:
            vida_enemigo = vida_enemigo-random.randint(5000, 10000)
            ladrilo_super_sonico = ladrilo_super_sonico - 1
            print("te quedan ",ladrilo_super_sonico," ladrilos super sonicos")
    if eleccion == 0:
        print("escapaste del enemigo")
        print("perdiste")
        input("ya perdiste toca enter para salir")
        exit()
    print("vida enemigo = ", vida_enemigo)
    print("vida jugador = ", vida_jugador)
if vida_enemigo <= 0:
    print("ganaste")
elif vida_jugador <= 0:
    print("perdiste")
    input("toca enter para salir")
    exit()
input("toca enter para seguir")
eleccion = int(input("1 = de -3 a 6 ladrilos supersonicos y 2 = de -1 a 2 ladrilos supersonicos "))
if eleccion == 1:
    ladrilossupersonicosccurados = random.randint(-3, 6)
if eleccion == 2:
    ladrilossupersonicosccurados = random.randint(-1, 2)
ladrilo_super_sonico += ladrilossupersonicosccurados
print("tenes:", ladrilossupersonicosccurados, "nuevos ladrilos supersonicos y tenes:", ladrilo_super_sonico, "ladrilos supersonicos en total")
input("toca enter para seguir")
print("""the                             ██                                             

 ██▒   █▓ ▄▄▄       ███▄ ▄███▓ ██▓███    ██ ██▀███  ▓█████
▓██░   █▒▒████▄    ▓██▒▀█▀ ██▒▓██░  ██ ▒▓██▓██ ▒ ██▒▓█   ▀
 ▓██  █▒░▒██  ▀█▄  ▓██    ▓██░▓██░ ██▓▒░▒██▓██ ░▄█ ▒▒███  
  ▒██ █░░░██▄▄▄▄██ ▒██    ▒██ ▒██▄█▓▒ ▒ ░██▒██▀▀█▄  ▒▓█  ▄
   ▒▀█░   ▓█   ▓██▒▒██▒   ░██▒▒██▒ ░  ░ ░██░██▓ ▒██▒░▒████
   ░ ▐░   ▒▒   ▓▒█░░ ▒░   ░  ░▒▓▒░ ░  ░ ░▓ ░ ▒▓ ░▒▓░░░ ▒░ 
   ░ ░░    ░   ▒▒ ░░  ░      ░░▒ ░       ▒   ░▒ ░ ▒░ ░ ░  
     ░░    ░   ▒   ░      ░   ░░         ▒    ░   ░    ░  
      ░        ░  ░       ░              ░    ░        ░  
""")
print(vampiro_foto)
print("/vampire/bah ufa que pasa que mala onda ufa que pasa uf upa")
input("toca enter para seguir")
print("/perro/no. es un adolesente *tenblando* ")
input("toca enter para seguir")
print("/relatador/era un adolesente ")
input("toca enter para seguir")
print("/fans/como va a pelear con un pive de 16 años ")
input("toca enter para seguir")
print("/fans/ ah es un mutante")
input("toca enter para seguir")
print("/perro/bueno antes de mas show a pelear")
print("pelea 7")
vida_enemigo = 20
while vida_enemigo > 0 and vida_jugador > 0:
    print("tenes tres opciones de ataque: 0 = salir, 1 = morder,  2 = auyentar, 3 =laudrilo super sonico ")
    eleccion = int(input("0, 1 2 o 3:"))
    vida_jugador = vida_jugador-random.randint(0, 500)
    if eleccion == 1:
       vida_enemigo = vida_enemigo-random.randint(-2,5)
    if eleccion == 2:
        vida_enemigo = vida_enemigo-random.randint(-1, 4)
    if eleccion == 3:
        if ladrilo_super_sonico > 0:
            vida_enemigo = vida_enemigo-random.randint(15, 25)
            ladrilo_super_sonico = ladrilo_super_sonico - 1
            print("te quedan ",ladrilo_super_sonico," ladrilos super sonicos")
    if eleccion == 0:
        print("escapaste del enemigo")
        print("perdiste")
        input("ya perdiste toca enter para salir")
        exit()
    print("vida enemigo = ", vida_enemigo)
    print("vida jugador = ", vida_jugador)
if vida_enemigo <= 0:
    print("ganaste")
elif vida_jugador <= 0:
    print("perdiste")
    input("toca enter para salir")
    exit()
input("toca enter para seguir")
print("la cuenta estaba mal faltan en realidad 3 mutantes cual elegis 1 2 o 3 glich red point o mutant dog ")
eleccion=int(input("cual es tu decicion"))
if eleccion == 1:
    print("""the
 ▄████   ██▓     ██▓▄▄▄█████▓  ▄████▄   ██░ ██ 
 ██▒ ▀█ ▓██▒   ▒▓██▒▓  ██▒ ▓▒ ▒██▀ ▀█ ▒▓██░ ██ 
▒██░▄▄▄ ▒██░   ▒▒██▒▒ ▓██░ ▒░ ▒▓█    ▄░▒██▀▀██ 
░▓█  ██ ▒██░   ░░██░░ ▓██▓ ░ ▒▒▓▓▄ ▄██ ░▓█ ░██ 
▒▓███▀▒▒░██████░░██░  ▒██▒ ░ ░▒ ▓███▀  ░▓█▒░██▓
░▒   ▒ ░░ ▒░▓   ░▓    ▒ ░░   ░░ ░▒ ▒    ▒ ░░▒░▒
 ░   ░ ░░ ░ ▒  ░ ▒ ░    ░       ░  ▒    ▒ ░▒░ ░
 ░   ░    ░ ░  ░ ▒ ░  ░       ░         ░  ░░ ░
     ░ ░    ░    ░            ░ ░       ░  ░  ░

""")
    print(glitch_foto)
    print("/glich/bihagifufegage error 401")
    input("presiona enter para seguir")
    print("/perro/despues de un adolesente un glich")
    print("/perro/es mejor un adolesente que un error sabes")
    vida_jugador = 4100
    vida_enemigo = 4000
    while vida_enemigo > 0 and vida_jugador > 0:
        print("tenes tres opciones de ataque: 0 = salir, 1 = morder,  2 = auyentar, 3 =laudrilo super sonico ")
        eleccion = int(input("0, 1 2 o 3:"))
        vida_jugador = vida_jugador-random.randint(0, 500)
        if eleccion == 1:
            vida_enemigo = vida_enemigo-random.randint(0,500)
        if eleccion == 2:
            vida_enemigo = vida_enemigo-random.randint(125, 375)
        if eleccion == 3:
            if ladrilo_super_sonico > 0:
                vida_enemigo = vida_enemigo-random.randint(300, 2000)
                ladrilo_super_sonico = ladrilo_super_sonico - 1
                print("te quedan ",ladrilo_super_sonico," ladrilos super sonicos")
        if eleccion == 0:
            print("escapaste del enemigo")
            print("perdiste")
            input("ya perdiste toca enter para salir")
            exit()
        print("vida enemigo = ", vida_enemigo)
        print("vida jugador = ", vida_jugador)
    if vida_enemigo <= 0:
        print("ganaste")
    elif vida_jugador <= 0:
        print("perdiste")
        input("toca enter para salir")
        exit()
    input("toca enter para seguir")
    print("""has derrotado a glich conpletaste el juego literalmente despues pone tu opinion te gusto o no queres una secuela
    credits
    graficos mantoto 2326
    jugabilidad mantoto 2326
    traduccion al aleman ingles y franses google ia
    gracias por jugar /por amor los desarolladores/
    ############################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################mensaje secreto eres bueno por jugar y entretenerte por este juego otra vez grasias por jugar
    """)
    input("ya ganaste toca enter para salir")
if eleccion == 2:
    print("""the
     ██▀███   ▓█████▓█████▄      ██▓███   ▒█████    ██▓ ███▄    █ ▄▄▄█████▓
    ▓██ ▒ ██▒ ▓█   ▀▒██▀ ██▌    ▓██░  ██ ▒██▒  ██▒▒▓██▒ ██ ▀█   █ ▓  ██▒ ▓▒
    ▓██ ░▄█ ▒ ▒███  ░██   █▌    ▓██░ ██▓▒▒██░  ██▒▒▒██▒▓██  ▀█ ██▒▒ ▓██░ ▒░
    ▒██▀▀█▄   ▒▓█  ▄░▓█▄   ▌    ▒██▄█▓▒ ▒▒██   ██░░░██░▓██▒  ▐▌██▒░ ▓██▓ ░ 
    ░██▓ ▒██▒▒░▒████░▒████▓     ▒██▒ ░  ░░ ████▓▒░░░██░▒██░   ▓██░  ▒██▒ ░ 
    ░ ▒▓ ░▒▓░░░░ ▒░  ▒▒▓  ▒     ▒▓▒░ ░  ░░ ▒░▒░▒░  ░▓  ░ ▒░   ▒ ▒   ▒ ░░   
      ░▒ ░ ▒ ░ ░ ░   ░ ▒  ▒     ░▒ ░       ░ ▒ ▒░ ░ ▒ ░░ ░░   ░ ▒░    ░    
      ░░   ░     ░   ░ ░  ░     ░░       ░ ░ ░ ▒  ░ ▒ ░   ░   ░ ░   ░      
       ░     ░   ░     ░                     ░ ░    ░           ░          
    """)    
    print(punto_rojo_foto)
    print("/punto rojo/ yo yoy el punto rojo tengo mucha vida pero me hases mucho daño bah ufa me parece feo xd")
    input("presiona enter para seguir")
    print("/perro/bueno es un punto no va a hacer muy dificil")
    print("segunda opcion de jefe final")
    vida_jugador = 4100
    vida_enemigo = 40000
    while vida_enemigo > 0 and vida_jugador > 0:
        print("tenes tres opciones de ataque: 0 = salir, 1 = morder,  2 = auyentar, 3 =laudrilo super sonico ")
        eleccion = int(input("0, 1 2 o 3:"))
        vida_jugador = vida_jugador-random.randint(0, 50)
        if eleccion == 1:
            vida_enemigo = vida_enemigo-random.randint(0,600)
        if eleccion == 2:
            vida_enemigo = vida_enemigo-random.randint(0, 375)
        if eleccion == 3:
            if ladrilo_super_sonico > 0:
                vida_enemigo = vida_enemigo-random.randint(300, 2000)
                ladrilo_super_sonico = ladrilo_super_sonico - 1
                print("te quedan ",ladrilo_super_sonico," ladrilos super sonicos")
        if eleccion == 0:
            print("escapaste del enemigo")
            print("perdiste")
            input("ya perdiste toca enter para salir")
            exit()
        print("vida enemigo = ", vida_enemigo)
        print("vida jugador = ", vida_jugador)
    if vida_enemigo <= 0:
        print("ganaste")
    elif vida_jugador <= 0:
        print("perdiste")
        input("toca enter para salir")
        exit()
    input("toca enter para seguir")
    print("""has derrotado a red point conpletaste el juego literalmente despues pone tu opinion te gusto o no queres una secuela
    credits
    graficos mantoto 2326
    jugabilidad mantoto 2326
    traduccion al aleman ingles y franses google ia y español mantoto 2326
    gracias por jugar /por amor los desarolladores/
    ##############################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################mensaje secreto eres bueno por jugar y entretenerte por este juego otra vez grasias por jugar
    """)
    input("ya ganaste toca enter para salir")
if eleccion == 3:
    print("""the
     ███▄ ▄███▓ █    ██ ▄▄▄█████▓ ▄▄▄      ███▄    █ ▄▄▄█████▓    ▓█████▄  ▒█████   ▄████ 
    ▓██▒▀█▀ ██▒ ██  ▓██▒▓  ██▒ ▓▒▒████▄    ██ ▀█   █ ▓  ██▒ ▓▒    ▒██▀ ██▌▒██▒  ██▒ ██▒ ▀█
    ▓██    ▓██░▓██  ▒██░▒ ▓██░ ▒░▒██  ▀█▄ ▓██  ▀█ ██▒▒ ▓██░ ▒░    ░██   █▌▒██░  ██▒▒██░▄▄▄
    ▒██    ▒██ ▓▓█  ░██░░ ▓██▓ ░ ░██▄▄▄▄██▓██▒  ▐▌██▒░ ▓██▓ ░     ░▓█▄   ▌▒██   ██░░▓█  ██
    ▒██▒   ░██▒▒▒█████▓   ▒██▒ ░ ▒▓█   ▓██▒██░   ▓██░  ▒██▒ ░     ░▒████▓ ░ ████▓▒░▒▓███▀▒
    ░ ▒░   ░  ░░▒▓▒ ▒ ▒   ▒ ░░   ░▒▒   ▓▒█░ ▒░   ▒ ▒   ▒ ░░        ▒▒▓  ▒ ░ ▒░▒░▒░ ░▒   ▒ 
    ░  ░      ░░░▒░ ░ ░     ░    ░ ░   ▒▒ ░ ░░   ░ ▒░    ░         ░ ▒  ▒   ░ ▒ ▒░  ░   ░ 
    ░      ░    ░░░ ░ ░   ░        ░   ▒     ░   ░ ░   ░           ░ ░  ░ ░ ░ ░ ▒   ░   ░ 
       ░      ░                    ░           ░                 ░        ░ ░       ░ 
    """)
    print(perro_mutante_foto)
    print("/perro mutante/gaull gaulll")
    vida_jugador = 20
    vida_enemigo = 20
    while vida_enemigo > 0 and vida_jugador > 0:
        print("tenes tres opciones de ataque: 0 = salir, 1 = morder,  2 = auyentar, 3 =laudrilo super sonico ")
        eleccion = int(input("0, 1 2 o 3:"))
        vida_jugador = vida_jugador-random.randint(0, 2)
        if eleccion == 1:
            vida_enemigo = vida_enemigo-random.randint(-1,2)
        if eleccion == 2:
            vida_enemigo = vida_enemigo-1
        if eleccion == 3:
            if ladrilo_super_sonico > 0:
                vida_enemigo = vida_enemigo-random.randint(5, 20)
                ladrilo_super_sonico = ladrilo_super_sonico - 1
                print("te quedan ",ladrilo_super_sonico," ladrilos super sonicos")
        if eleccion == 0:
            print("escapaste del enemigo")
            print("perdiste")
            input("ya perdiste toca enter para salir")
            exit()
        print("vida enemigo = ", vida_enemigo)
        print("vida jugador = ", vida_jugador)
    if vida_enemigo <= 0:
        print("ganaste")
    elif vida_jugador <= 0:
        print("perdiste")
        input("toca enter para salir")
        exit()
    input("toca enter para seguir")
    print("""has derrotado a mutant dog conpletaste el juego literalmente despues pone tu opinion te gusto o no queres una secuela
    credits
    graficos mantoto 2326
    jugabilidad mantoto 2326
    traduccion al aleman ingles y franses google ia y español mantoto 2326
    gracias por jugar /por amor los desarolladores/
    ##############################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################mensaje secreto eres bueno por jugar y entretenerte por este juego otra vez grasias por jugar
    """)
    input("ya ganaste toca enter para salir")
