// Script para modo escuro e funcionalidades dinâmicas

// Verificar preferência de modo escuro no localStorage
document.addEventListener('DOMContentLoaded', function() {
    const darkModeToggle = document.getElementById('darkModeToggle');
    const isDarkMode = localStorage.getItem('darkMode') === 'true';
    
    if (isDarkMode) {
        document.body.classList.add('dark-mode');
        darkModeToggle.innerHTML = '<i class="fas fa-sun"></i>';
    }
    
    // Evento para alternar modo escuro
    darkModeToggle.addEventListener('click', function() {
        document.body.classList.toggle('dark-mode');
        const isDark = document.body.classList.contains('dark-mode');
        localStorage.setItem('darkMode', isDark);
        darkModeToggle.innerHTML = isDark ? '<i class="fas fa-sun"></i>' : '<i class="fas fa-moon"></i>';
        
        // Recarregar gráficos se existirem
        if (typeof consumoChart !== 'undefined' && consumoChart) {
            location.reload();
        }
    });
});

// Função para animar números
function animarNumero(elemento, valor, duracao = 1000) {
    const inicio = 0;
    const incremento = valor / (duracao / 16);
    let atual = inicio;
    
    const intervalo = setInterval(() => {
        atual += incremento;
        if (atual >= valor) {
            elemento.textContent = valor.toFixed(2);
            clearInterval(intervalo);
        } else {
            elemento.textContent = atual.toFixed(2);
        }
    }, 16);
}

// Função para adicionar efeito de fade-in aos elementos
function adicionarFadeIn() {
    const elementos = document.querySelectorAll('.card');
    elementos.forEach((el, index) => {
        el.style.opacity = '0';
        el.style.transform = 'translateY(20px)';
        setTimeout(() => {
            el.style.transition = 'opacity 0.5s ease, transform 0.5s ease';
            el.style.opacity = '1';
            el.style.transform = 'translateY(0)';
        }, index * 100);
    });
}

// Executar fade-in ao carregar
window.addEventListener('load', adicionarFadeIn);

// Função para formatar moeda
function formatarMoeda(valor) {
    return new Intl.NumberFormat('pt-BR', {
        style: 'currency',
        currency: 'BRL'
    }).format(valor);
}

// Função para formatar números com separador de milhar
function formatarNumero(numero) {
    return numero.toLocaleString('pt-BR', {
        minimumFractionDigits: 2,
        maximumFractionDigits: 2
    });
}

// Adicionar efeito de ripple aos botões
document.querySelectorAll('.btn-primary').forEach(btn => {
    btn.addEventListener('click', function(e) {
        const ripple = document.createElement('span');
        const rect = this.getBoundingClientRect();
        const size = Math.max(rect.width, rect.height);
        const x = e.clientX - rect.left - size / 2;
        const y = e.clientY - rect.top - size / 2;
        
        ripple.style.width = ripple.style.height = size + 'px';
        ripple.style.left = x + 'px';
        ripple.style.top = y + 'px';
        ripple.classList.add('ripple');
        
        this.appendChild(ripple);
        
        setTimeout(() => ripple.remove(), 600);
    });
});

// Adicionar estilos para o efeito ripple
const style = document.createElement('style');
style.textContent = `
    .btn-primary {
        position: relative;
        overflow: hidden;
    }
    
    .ripple {
        position: absolute;
        border-radius: 50%;
        background: rgba(255, 255, 255, 0.6);
        transform: scale(0);
        animation: ripple-animation 0.6s ease-out;
        pointer-events: none;
    }
    
    @keyframes ripple-animation {
        to {
            transform: scale(4);
            opacity: 0;
        }
    }
`;
document.head.appendChild(style);

// Função para mostrar notificações
function mostrarNotificacao(mensagem, tipo = 'sucesso') {
    const notificacao = document.createElement('div');
    notificacao.style.cssText = `
        position: fixed;
        top: 20px;
        right: 20px;
        padding: 15px 20px;
        border-radius: 8px;
        color: white;
        font-weight: 600;
        z-index: 9999;
        animation: slideIn 0.3s ease-out;
    `;
    
    if (tipo === 'sucesso') {
        notificacao.style.backgroundColor = '#10b981';
    } else if (tipo === 'erro') {
        notificacao.style.backgroundColor = '#ef4444';
    } else if (tipo === 'aviso') {
        notificacao.style.backgroundColor = '#f59e0b';
    }
    
    notificacao.textContent = mensagem;
    document.body.appendChild(notificacao);
    
    setTimeout(() => {
        notificacao.style.animation = 'slideOut 0.3s ease-out';
        setTimeout(() => notificacao.remove(), 300);
    }, 3000);
}

// Adicionar animações de slide
const animacoes = document.createElement('style');
animacoes.textContent = `
    @keyframes slideIn {
        from {
            transform: translateX(400px);
            opacity: 0;
        }
        to {
            transform: translateX(0);
            opacity: 1;
        }
    }
    
    @keyframes slideOut {
        from {
            transform: translateX(0);
            opacity: 1;
        }
        to {
            transform: translateX(400px);
            opacity: 0;
        }
    }
`;
document.head.appendChild(animacoes);

// Função para atualizar dados em tempo real (simulado)
function atualizarDadosEmTempoReal() {
    setInterval(() => {
        // Simular atualização de dados
        const consumoAtual = document.querySelector('.metric-value');
        if (consumoAtual) {
            const novoConsumo = (Math.random() * 20 + 15).toFixed(2);
            // Não atualizar automaticamente para não confundir o usuário
        }
    }, 5000);
}

// Iniciar atualização em tempo real
// atualizarDadosEmTempoReal();
