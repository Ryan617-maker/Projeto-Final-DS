from flask import Flask, render_template, request, jsonify
import json
from datetime import datetime, timedelta
import random

app = Flask(__name__)

# Dados simulados de consumo de energia (histórico)
def gerar_dados_consumo():
    """Gera dados simulados de consumo de energia para os últimos 30 dias"""
    dados = []
    hoje = datetime.now()
    for i in range(30, -1, -1):
        data = (hoje - timedelta(days=i)).strftime('%d/%m')
        consumo = round(random.uniform(15, 35), 2)
        dados.append({'data': data, 'consumo': consumo})
    return dados

# Dados simulados de ranking sustentável
RANKING_DATA = [
    {'posicao': 1, 'usuario': 'Sala Verde', 'consumo': 12.5, 'co2': 5.2, 'pontos': 950},
    {'posicao': 2, 'usuario': 'Escritório Eco', 'consumo': 18.3, 'co2': 7.6, 'pontos': 890},
    {'posicao': 3, 'usuario': 'Seu Consumo', 'consumo': 24.7, 'co2': 10.3, 'pontos': 750},
    {'posicao': 4, 'usuario': 'Sala Padrão', 'consumo': 32.1, 'co2': 13.4, 'pontos': 620},
    {'posicao': 5, 'usuario': 'Escritório A', 'consumo': 38.9, 'co2': 16.2, 'pontos': 480},
]

# Distribuição de consumo por equipamento
DISTRIBUICAO_CONSUMO = [
    {'equipamento': 'Ar-condicionado', 'percentual': 45},
    {'equipamento': 'Iluminação', 'percentual': 20},
    {'equipamento': 'Computadores', 'percentual': 20},
    {'equipamento': 'Outros', 'percentual': 15},
]

def calcular_recomendacoes(consumo_atual, tipo_lampada, horas_ac, horas_uso_diario):
    """Gera recomendações baseadas nos dados de consumo"""
    recomendacoes = []
    
    if tipo_lampada == 'comum':
        economia = round(consumo_atual * 0.20, 2)
        recomendacoes.append({
            'titulo': 'Trocar Lâmpadas por LED',
            'descricao': f'Substituir lâmpadas comuns por LED pode economizar até {economia} kWh/mês',
            'impacto': f'Redução de {round(economia * 0.42, 2)} kg CO₂',
            'prioridade': 'alta',
            'icone': '💡'
        })
    
    if horas_ac > 6:
        economia = round(consumo_atual * 0.15, 2)
        recomendacoes.append({
            'titulo': 'Otimizar Uso de Ar-condicionado',
            'descricao': 'Reduzir o uso em horários de pico pode economizar significativamente',
            'impacto': f'Redução de {round(economia * 0.42, 2)} kg CO₂',
            'prioridade': 'alta',
            'icone': '❄️'
        })
    
    if consumo_atual > 30:
        recomendacoes.append({
            'titulo': 'Auditoria Energética Completa',
            'descricao': 'Seu consumo está acima da média. Recomendamos uma análise detalhada',
            'impacto': 'Potencial de 25-30% de economia',
            'prioridade': 'alta',
            'icone': '📊'
        })
    else:
        recomendacoes.append({
            'titulo': 'Manutenha a Eficiência',
            'descricao': 'Seu consumo está dentro dos padrões sustentáveis',
            'impacto': 'Continue monitorando regularmente',
            'prioridade': 'baixa',
            'icone': '✅'
        })
    
    if horas_uso_diario < 8:
        recomendacoes.append({
            'titulo': 'Desligar Equipamentos em Standby',
            'descricao': 'Equipamentos em standby consomem 5-10% de energia desnecessariamente',
            'impacto': f'Redução de {round(consumo_atual * 0.07, 2)} kg CO₂',
            'prioridade': 'média',
            'icone': '🔌'
        })
    
    return recomendacoes

@app.route('/')
def index():
    """Página principal com dashboard"""
    dados_consumo = gerar_dados_consumo()
    consumo_atual = dados_consumo[-1]['consumo']
    consumo_medio = round(sum(d['consumo'] for d in dados_consumo) / len(dados_consumo), 2)
    co2_estimado = round(consumo_atual * 0.42, 2)  # 1 kWh ≈ 0.42 kg CO₂
    economia_gerada = round((consumo_medio - consumo_atual) * 0.42, 2)
    
    return render_template('index.html', 
                         consumo_atual=consumo_atual,
                         consumo_medio=consumo_medio,
                         co2_estimado=co2_estimado,
                         economia_gerada=economia_gerada)

@app.route('/dados')
def obter_dados():
    """Retorna dados JSON para os gráficos"""
    dados_consumo = gerar_dados_consumo()
    
    return jsonify({
        'consumo': dados_consumo,
        'distribuicao': DISTRIBUICAO_CONSUMO,
        'ranking': RANKING_DATA
    })

@app.route('/simular', methods=['POST'])
def simular_economia():
    """Processa a simulação de economia de energia"""
    try:
        dados = request.get_json()
        tipo_lampada = dados.get('tipo_lampada', 'comum')
        horas_ac = float(dados.get('horas_ac', 6))
        horas_uso = float(dados.get('horas_uso', 8))
        consumo_base = float(dados.get('consumo_base', 24.7))
        
        # Cálculo de economia
        economia_lampada = 0.20 if tipo_lampada == 'led' else 0
        economia_ac = 0.15 if horas_ac < 4 else (0.08 if horas_ac < 6 else 0)
        economia_standby = 0.07
        
        economia_total_percentual = economia_lampada + economia_ac + economia_standby
        economia_kwh = round(consumo_base * economia_total_percentual, 2)
        reducao_co2 = round(economia_kwh * 0.42, 2)
        economia_mensal = round(economia_kwh * 30 * 0.50, 2)  # R$ 0.50 por kWh (aproximado)
        
        # Gerar recomendações
        recomendacoes = calcular_recomendacoes(consumo_base, tipo_lampada, horas_ac, horas_uso)
        
        return jsonify({
            'sucesso': True,
            'economia_kwh': economia_kwh,
            'reducao_co2': reducao_co2,
            'economia_mensal': economia_mensal,
            'recomendacoes': recomendacoes
        })
    except Exception as e:
        return jsonify({'sucesso': False, 'erro': str(e)}), 400

@app.route('/ranking')
def ranking():
    """Página de ranking sustentável"""
    return render_template('ranking.html', ranking=RANKING_DATA)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)