Markdown
# 🔮 Proyecto: El Oráculo Social (Sistema de Razonamiento Lógico)

## 1. Definición del Problema
Las interacciones sociales modernas, especialmente a través de medios digitales, suelen ser ambiguas y confusas. El **Oráculo Social** es un sistema experto basado en Lógica Proposicional que tiene como objetivo inferir las intenciones reales o el estado emocional de una persona (estados ocultos) a partir de un conjunto de señales y comportamientos observables (evidencia). Se utiliza la lógica proposicional porque permite modelar decisiones discretas (verdadero/falso) y utilizar encadenamiento hacia adelante (Forward Chaining) y demostración por refutación para deducir conclusiones de forma determinista.

---

## 2. Diccionario de Variables

### Señales Observables (Evidencia)
| Variable | Descripción |
| :--- | :--- |
| `visto` | La persona lee el mensaje pero no responde (deja en visto). |
| `tarda_responder` | La persona tarda un tiempo inusualmente largo (ej. > 1 hora) en contestar. |
| `respuestas_cortas` | La persona responde únicamente con monosílabos ("ok", "jaja", "sí"). |
| `publica_historias` | La persona sube contenido a redes sociales (Instagram, WhatsApp) mientras ignora mensajes. |
| `inicia_conversacion` | La persona toma la iniciativa de mandar el primer mensaje. |
| `busca_contacto_fisico` | En persona, rompe la barrera del tacto (ej. toca el brazo o el hombro). |
| `menciona_amigos` | Habla recurrentemente de otras personas con las que sale o de sus amistades. |
| `dice_estar_ocupado` | Expresa explícitamente a través de texto que no tiene tiempo libre. |

### Estados Ocultos (Conclusiones)
| Variable | Descripción |
| :--- | :--- |
| `enojado` | La persona está molesta con el usuario. |
| `desinteres` | Existe una falta de interés general en mantener la interacción. |
| `ocupado` | La persona tiene compromisos legítimos que le impiden responder. |
| `interes_romantico` | La persona tiene un interés que trasciende la amistad. |
| `solo_amistad` | La persona ve al usuario estrictamente en la "friendzone". |
| `mintiendo` | La justificación de la persona no coincide con sus acciones. |
| `ghosting` | Es inminente la interrupción total de la comunicación. |
| `invitar_salir` | Decisión final recomendada por el sistema. |

---

## 3. Especificación de la Base de Conocimiento (KB)

El sistema funciona con un motor de inferencia basado en 10 reglas lógicas.

**Regla 1: El enojo activo**
* **Lenguaje Natural:** Si te deja en visto Y publica historias, entonces está enojado.
* **Lógica Formal:** $(\text{visto} \land \text{publica\_historias}) \rightarrow \text{enojado}$
* **Justificación:** Ignorar un mensaje directo mientras se interactúa públicamente en redes denota una evasión intencional.

**Regla 2: El desinterés pasivo**
* **Lenguaje Natural:** Si tarda en responder Y da respuestas cortas, entonces hay desinterés.
* **Lógica Formal:** $(\text{tarda\_responder} \land \text{respuestas\_cortas}) \rightarrow \text{desinteres}$
* **Justificación:** La baja inversión de tiempo y esfuerzo en la comunicación es el principal indicador de apatía.

**Regla 3: El ocupado legítimo**
* **Lenguaje Natural:** Si tarda en responder, pero NO publica historias, entonces está realmente ocupado.
* **Lógica Formal:** $(\text{tarda\_responder} \land \neg\text{publica\_historias}) \rightarrow \text{ocupado}$
* **Justificación:** La ausencia de actividad digital paralela valida la falta de disponibilidad de la persona.

**Regla 4: Interés romántico explícito**
* **Lenguaje Natural:** Si inicia la conversación Y busca contacto físico, entonces hay interés romántico.
* **Lógica Formal:** $(\text{inicia\_conversacion} \land \text{busca\_contacto\_fisico}) \rightarrow \text{interes\_romantico}$
* **Justificación:** Proactividad combinada con cercanía física son los biomarcadores sociales más fuertes de atracción.

**Regla 5: Exclusión de estados**
* **Lenguaje Natural:** Si está enojado, entonces NO tiene interés romántico en ese momento.
* **Lógica Formal:** $\text{enojado} \rightarrow \neg\text{interes\_romantico}$
* **Justificación:** Regla de consistencia lógica; un estado de hostilidad anula temporalmente la atracción.

**Regla 6: La Friendzone**
* **Lenguaje Natural:** Si menciona a otros prospectos/amigos Y NO busca contacto físico, entonces es solo amistad.
* **Lógica Formal:** $(\text{menciona\_amigos} \land \neg\text{busca\_contacto\_fisico}) \rightarrow \text{solo\_amistad}$
* **Justificación:** Hablar de terceros elimina la tensión romántica, confirmando un encuadre platónico.

**Regla 7: Detección de mentiras**
* **Lenguaje Natural:** Si dice estar ocupado, pero publica historias, entonces está mintiendo.
* **Lógica Formal:** $(\text{dice\_estar\_ocupado} \land \text{publica\_historias}) \rightarrow \text{mintiendo}$
* **Justificación:** La contradicción directa entre la declaración verbal y la evidencia observable.

**Regla 8: Predicción de Ghosting**
* **Lenguaje Natural:** Si hay desinterés deducido Y te deja en visto, entonces ocurrirá ghosting.
* **Lógica Formal:** $(\text{desinteres} \land \text{visto}) \rightarrow \text{ghosting}$
* **Justificación:** Utiliza encadenamiento; un estado oculto previo (desinterés) sumado a una nueva infracción culmina en el abandono de la interacción.

**Regla 9: El beneficio de la duda**
* **Lenguaje Natural:** Si dice estar ocupado Y el sistema dedujo que realmente está ocupado, entonces NO está mintiendo.
* **Lógica Formal:** $(\text{dice\_estar\_ocupado} \land \text{ocupado}) \rightarrow \neg\text{mintiendo}$
* **Justificación:** Validación de congruencia entre lo que la persona afirma y lo que el sistema infiere.

**Regla 10: Acción recomendada (Luz Verde)**
* **Lenguaje Natural:** Si hay interés romántico Y NO se dedujo que es solo amistad, entonces se debe invitar a salir.
* **Lógica Formal:** $(\text{interes\_romantico} \land \neg\text{solo\_amistad}) \rightarrow \text{invitar\_salir}$
* **Justificación:** Conclusión final accionable del sistema para el usuario una vez superadas las barreras lógicas.

---

## 4. Implementación del Motor Lógico

El motor lógico fue implementado en Python utilizando la librería `sympy`. En lugar de evaluar tablas de verdad (lo cual sería ineficiente), el sistema utiliza el algoritmo de **Demostración por Refutación (Entailment)** auxiliado por la función `satisfiable`.

Para determinar si un estado oculto $Q$ es verdadero dado el conocimiento $KB$ y los hechos $H$:
Se evalúa la satisfacibilidad de $(KB \land H) \land \neg Q$.
Si el resultado es `False` (insatisfacible), significa que asumir $\neg Q$ rompe la base de conocimiento, por lo tanto, $Q$ es lógicamente verdadero (Confirmado). Si asumir $Q$ rompe el conocimiento, es falso (Descartado). Si ninguna de las dos suposiciones rompe el sistema, el estado es "Incierto" (faltan datos).

---

## 5. Guía de Uso y Demo

### Instalación Local
1. Clona este repositorio.
2. Crea un entorno virtual e instala las dependencias:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   pip install streamlit sympy