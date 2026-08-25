from flask import Flask, render_template, request, jsonify
import math

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/calcular', methods=['POST'])
def calcular():
    data = request.json
    
    # 1. Trajeto e Ladrilhos
    score_trajeto = 0
    if data.get('ladrilho_inicio', False):
        score_trajeto += 5
        
    score_trajeto += int(data.get('ladrilhos_1a', 0)) * 5
    score_trajeto += int(data.get('ladrilhos_2a', 0)) * 3
    score_trajeto += int(data.get('ladrilhos_3a', 0)) * 1
    
    # 2. Perigos e Obstáculos
    score_trajeto += int(data.get('obstaculos', 0)) * 20
    score_trajeto += int(data.get('gangorras', 0)) * 20
    score_trajeto += int(data.get('intersecoes', 0)) * 10
    score_trajeto += int(data.get('gaps', 0)) * 10
    score_trajeto += int(data.get('rampas', 0)) * 10
    score_trajeto += int(data.get('lombadas', 0)) * 10
    
    # 3. Chegada
    score_chegada = 0
    falhas_progresso = int(data.get('falhas_progresso', 0))
    if data.get('chegada_alcancada', False):
        # A pontuação do ladrilho de chegada não pode ser negativa
        score_chegada = max(0, 60 - (5 * falhas_progresso))
        
    base_score = score_trajeto + score_chegada
    
    # 4. Multiplicadores (Sala de Resgate)
    multiplier = 1.0
    
    vivas_verde = min(2, int(data.get('vivas_verde', 0))) # Máximo 2 vivas
    morta_vermelha = min(1, int(data.get('morta_vermelha', 0))) # Máximo 1 morta
    invertidas = min(3, int(data.get('invertidas', 0))) # Máximo 3 invertidas
    
    for _ in range(vivas_verde):
        multiplier *= 1.3
    for _ in range(morta_vermelha):
        multiplier *= 1.3
    for _ in range(invertidas):
        multiplier *= 1.1
        
    # 5. Desafio Surpresa (Fase Estadual)
    if data.get('desafio_surpresa', False):
        multiplier *= 1.5
        
    # A pontuação final será arredondada para cima até o inteiro mais próximo
    final_score = math.ceil(base_score * multiplier)
    
    return jsonify({
        'base_score': base_score,
        'multiplier': round(multiplier, 4),
        'final_score': final_score
    })

if __name__ == '__main__':
    app.run(debug=True, port=5000)
