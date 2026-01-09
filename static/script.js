document.addEventListener('DOMContentLoaded', () => {
    const form = document.getElementById('signup-form');
    const messageDiv = document.getElementById('message');
    const submitButton = document.getElementById('submit-button');

    form.addEventListener('submit', async (event) => {
        event.preventDefault(); // Impede o envio tradicional do formulário

        const name = document.getElementById('name').value;
        const email = document.getElementById('email').value;
        const password = document.getElementById('password').value;
        
        // Desabilita o botão para evitar múltiplos envios
        submitButton.disabled = true;
        submitButton.textContent = 'Enviando...';
        messageDiv.className = 'message'; // Reseta a mensagem
        messageDiv.textContent = '';

        try {
            const response = await fetch('/api/users/', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                    name: name,
                    email: email,
                    password: password,
                }),
            });

            const result = await response.json();

            if (response.ok) {
                // Sucesso (status 201)
                messageDiv.className = 'message success';
                messageDiv.textContent = `Usuário "${result.name}" criado com sucesso!`;
                form.reset(); // Limpa o formulário
            } else {
                // Erro (status 400, 422, etc.)
                messageDiv.className = 'message error';
                messageDiv.textContent = `Erro: ${result.detail || 'Ocorreu um problema.'}`;
            }
        } catch (error) {
            // Erro de rede ou outro problema inesperado
            messageDiv.className = 'message error';
            messageDiv.textContent = 'Erro de conexão. Tente novamente mais tarde.';
            console.error('Fetch error:', error);
        } finally {
            // Reabilita o botão após a tentativa de envio
            submitButton.disabled = false;
            submitButton.textContent = 'Criar Conta';
        }
    });
});
