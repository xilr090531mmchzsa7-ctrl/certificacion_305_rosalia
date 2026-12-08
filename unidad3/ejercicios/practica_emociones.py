import random

emociones = [
    "enojo","alegria","trizteza","miedo","sorpresa",
    "verguenza","asco","orgullo","frustacion","alivio"
]

numeros = list(range(1, 20))
random.shuffle(emociones)

# Elegimos un alumno distinto par hacer mimica en cada ronda.
actores = random.sample(numeros, len(emociones))
adivinadores_usados = set()
for ronda, (actor, emocion) in enumerate(zip(actores, emociones), start=1):
    candidatos = [
        numero for numero in numeros
        if numero != actor and numero not in adivinadores_usados
    
    ]

    adivinador = random.choice(candidatos)
    avinadores_usados.add(adivinador)

    print(f"\nRonda {ronda}")
    print(f"hace mimica el numero {actor}")
    print
