document.addEventListener('DOMContentLoaded', function() {
    const tg = window.Telegram.WebApp;
    tg.ready();

    const startButton = document.getElementById('start-button');
    const nextButton = document.getElementById('next-button');
    const textContainer = document.getElementById('text-container');

    let englishText = '';
    let russianText = '';

    // Function to call the backend and get the LLM response
    async function getLLMResponse() {
        if (!tg.initData) {
            return { error: 'Telegram initData not found. Please open this app through Telegram.' };
        }

        try {
            // Replace with your actual backend URL if you deploy it
            const response = await fetch('http://127.0.0.1:5001/generate', {
                headers: {
                    // Send the initData string in the Authorization header
                    'Authorization': `tma ${tg.initData}`
                }
            });
            if (!response.ok) {
                const errorData = await response.json();
                throw new Error(errorData.error || `HTTP error! status: ${response.status}`);
            }
            return await response.json();
        } catch (error) {
            console.error('There was a problem with the fetch operation:', error);
            // Return an object with an error message to be displayed to the user
            return { error: `Failed to generate text: ${error.message}` };
        }
    }

    startButton.addEventListener('click', async function() {
        textContainer.innerText = 'Generating...';
        startButton.style.display = 'none';
        nextButton.style.display = 'none';

        const response = await getLLMResponse();

        if (response.error) {
            textContainer.innerText = response.error;
            startButton.style.display = 'inline-block';
        } else {
            englishText = response.english;
            russianText = response.russian;
            textContainer.innerText = russianText;
            nextButton.style.display = 'inline-block';
        }
    });

    nextButton.addEventListener('click', function() {
        textContainer.innerText = englishText;
        nextButton.style.display = 'none';
        startButton.style.display = 'inline-block';
    });
});
