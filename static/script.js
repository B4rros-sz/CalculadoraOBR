document.addEventListener('DOMContentLoaded', () => {
    const form = document.getElementById('calc-form');
    const inputs = form.querySelectorAll('input');

    const updateScore = async () => {
        const formData = new FormData(form);
        const data = {};
        
        // Coletar valores
        for (let [key, value] of formData.entries()) {
            if (form.elements[key].type === 'checkbox') {
                data[key] = form.elements[key].checked;
            } else {
                data[key] = parseInt(value) || 0;
            }
        }

        // Checkboxes não marcados não aparecem no FormData
        form.querySelectorAll('input[type="checkbox"]').forEach(cb => {
            if (!cb.checked) data[cb.name] = false;
        });

        // Enviar requisição para calcular
        try {
            const response = await fetch('/calcular', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify(data)
            });
            
            if (response.ok) {
                const result = await response.json();
                
                // Atualizar UI com uma leve animação
                document.getElementById('res-base').textContent = result.base_score;
                document.getElementById('res-mult').textContent = result.multiplier + 'x';
                
                const resFinal = document.getElementById('res-final');
                if (resFinal.textContent !== result.final_score.toString()) {
                    resFinal.style.opacity = '0.5';
                    setTimeout(() => {
                        resFinal.textContent = result.final_score;
                        resFinal.style.opacity = '1';
                    }, 100);
                }
            }
        } catch (error) {
            console.error("Erro na comunicação com a API:", error);
        }
    };

    // Atualização em tempo real quando o usuário digita/clica
    inputs.forEach(input => {
        input.addEventListener('input', updateScore);
    });

    // Chamada inicial para garantir zeros populados
    updateScore();
});
