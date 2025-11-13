tempo_segundos = (42*60 + 42)
distancia_milhas = (10/1.61)

velocidade_segundos_milhas = tempo_segundos//distancia_milhas
minutos_velocidade = velocidade_segundos_milhas // 60
segundos_velocidade = velocidade_segundos_milhas % 60 

print(velocidade_segundos_milhas)
print(minutos_velocidade)
print(segundos_velocidade)

tempo_horas = tempo_segundos/3600
velocidade_milhas_hora = distancia_milhas / tempo_horas
print(velocidade_milhas_hora)

velocidade_km_hora = velocidade_milhas_hora * 1.61
print(velocidade_km_hora)