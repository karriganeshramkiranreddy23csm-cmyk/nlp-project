document.addEventListener('DOMContentLoaded', () => {
    const rawTextEl = document.getElementById('raw-text');
    const processBtn = document.getElementById('process-btn');
    const btnLoader = document.getElementById('btn-loader');
    const btnText = processBtn.querySelector('span');
    
    const emptyState = document.getElementById('empty-state');
    const resultsContainer = document.getElementById('results');
    const sentencesOutput = document.getElementById('sentences-output');
    const tokensOutput = document.getElementById('tokens-output');

    const confLower = document.getElementById('conf-lowercase');
    const confPunct = document.getElementById('conf-punctuation');
    const confStops = document.getElementById('conf-stopwords');
    const confNums = document.getElementById('conf-numbers');
    const confLemm = document.getElementById('conf-lemmatize');
    const confEmojis = document.getElementById('conf-emojis');

    processBtn.addEventListener('click', async () => {
        const textStr = rawTextEl.value.trim();
        if (!textStr) {
            alert('Please enter some text to process!');
            return;
        }

        processBtn.disabled = true;
        btnText.style.display = 'none';
        btnLoader.style.display = 'block';

        const payload = {
            text: textStr,
            lowercase: confLower.checked,
            remove_punctuation: confPunct.checked,
            remove_stopwords: confStops.checked,
            remove_numbers: confNums.checked,
            lemmatize: confLemm.checked,
            handle_emojis: confEmojis.value
        };

        try {
            const response = await fetch('/api/process', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify(payload)
            });

            const jsonResponse = await response.json();

            if (!response.ok) {
                throw new Error(jsonResponse.detail || 'API error');
            }

            renderResults(jsonResponse.data);
            
        } catch (error) {
            console.error('Error:', error);
            alert('An error occurred during processing: ' + error.message);
        } finally {
            processBtn.disabled = false;
            btnText.style.display = 'block';
            btnLoader.style.display = 'none';
        }
    });

    function renderResults(data) {
        emptyState.style.display = 'none';
        resultsContainer.style.display = 'flex';

        sentencesOutput.innerHTML = '';
        if (data.sentences && data.sentences.length > 0) {
            data.sentences.forEach(sent => {
                const div = document.createElement('div');
                div.className = 'sentence-pill';
                div.textContent = sent;
                sentencesOutput.appendChild(div);
            });
        } else {
            sentencesOutput.innerHTML = '<p style="color: var(--text-sec); font-style: italic;">No sentences generated (text might be empty after filtering).</p>';
        }

        tokensOutput.innerHTML = '';
        if (data.tokens && data.tokens.length > 0) {
            data.tokens.forEach((tokenArray, idx) => {
                const groupDiv = document.createElement('div');
                groupDiv.className = 'token-group';
                
                const idxSpan = document.createElement('span');
                idxSpan.style.color = 'var(--text-sec)';
                idxSpan.style.fontSize = '0.8rem';
                idxSpan.style.marginRight = '8px';
                idxSpan.style.alignSelf = 'center';
                idxSpan.textContent = `S${idx + 1}:`;
                groupDiv.appendChild(idxSpan);

                tokenArray.forEach(token => {
                    const pill = document.createElement('span');
                    pill.className = 'token-pill';
                    pill.textContent = token;
                    groupDiv.appendChild(pill);
                });

                if (tokenArray.length === 0) {
                    const empty = document.createElement('span');
                    empty.className = 'token-pill';
                    empty.style.background = 'transparent';
                    empty.style.borderStyle = 'dashed';
                    empty.textContent = 'Empty list';
                    groupDiv.appendChild(empty);
                }

                tokensOutput.appendChild(groupDiv);
            });
        } else {
            tokensOutput.innerHTML = '<p style="color: var(--text-sec); font-style: italic;">No tokens found.</p>';
        }
    }
});
