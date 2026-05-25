from sympy.logic.boolalg import And, Not, Implies
from sympy.abc import symbols
from sympy.logic.inference import satisfiable

# 1. Definimos TODAS las variables (Señales)
(visto, tarda_responder, respuestas_cortas, publica_historias, 
 inicia_conversacion, busca_contacto_fisico, menciona_amigos, dice_estar_ocupado) = symbols(
    'visto tarda_responder respuestas_cortas publica_historias inicia_conversacion busca_contacto_fisico menciona_amigos dice_estar_ocupado'
)

# Definimos TODAS las variables (Estados Ocultos)
(enojado, desinteres, ocupado, interes_romantico, 
 solo_amistad, mintiendo, ghosting, invitar_salir) = symbols(
    'enojado desinteres ocupado interes_romantico solo_amistad mintiendo ghosting invitar_salir'
)

# 2. Creamos la Base de Conocimiento (KB) con las 10 Reglas
KB = [
    # Regla 1: (visto AND publica_historias) -> enojado
    Implies(And(visto, publica_historias), enojado),
    
    # Regla 2: (tarda_responder AND respuestas_cortas) -> desinteres
    Implies(And(tarda_responder, respuestas_cortas), desinteres),
    
    # Regla 3: (tarda_responder AND NOT publica_historias) -> ocupado
    Implies(And(tarda_responder, Not(publica_historias)), ocupado),
    
    # Regla 4: (inicia_conversacion AND busca_contacto_fisico) -> interes_romantico
    Implies(And(inicia_conversacion, busca_contacto_fisico), interes_romantico),
    
    # Regla 5: enojado -> NOT interes_romantico
    Implies(enojado, Not(interes_romantico)),
    
    # Regla 6: (menciona_amigos AND NOT busca_contacto_fisico) -> solo_amistad
    Implies(And(menciona_amigos, Not(busca_contacto_fisico)), solo_amistad),
    
    # Regla 7: (dice_estar_ocupado AND publica_historias) -> mintiendo
    Implies(And(dice_estar_ocupado, publica_historias), mintiendo),
    
    # Regla 8: (desinteres AND visto) -> ghosting
    Implies(And(desinteres, visto), ghosting),
    
    # Regla 9: (dice_estar_ocupado AND ocupado) -> NOT mintiendo
    Implies(And(dice_estar_ocupado, ocupado), Not(mintiendo)),
    
    # Regla 10: (interes_romantico AND NOT solo_amistad) -> invitar_salir
    Implies(And(interes_romantico, Not(solo_amistad)), invitar_salir)
]

# 3. Función de inferencia
def consultar_oraculo(hechos_activos):
    # Unimos todo el conocimiento
    conocimiento_total = And(*KB, *hechos_activos)
    
    estados_a_evaluar = [
        enojado, desinteres, ocupado, interes_romantico, 
        solo_amistad, mintiendo, ghosting, invitar_salir
    ]
    
    resultados = {}
    
    for estado in estados_a_evaluar:
        # Prueba por refutación
        es_verdadero = not satisfiable(And(conocimiento_total, Not(estado)))
        es_falso = not satisfiable(And(conocimiento_total, estado))
        
        if es_verdadero:
            resultados[estado.name] = "Confirmado"
        elif es_falso:
            resultados[estado.name] = "Descartado"
        else:
            resultados[estado.name] = "Incierto"
            
    return resultados