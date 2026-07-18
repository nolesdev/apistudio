document.addEventListener('DOMContentLoaded', () => {
    console.log('apistudio loaded');
    
    document.getElementById('send-btn').addEventListener('click', async () => {
        const method = document.getElementById('method').value;
        const url = document.getElementById('url').value;
        const bodyStr = document.getElementById('body-input').value;
        
        let body = null;
        if (bodyStr) {
            try {
                body = JSON.parse(bodyStr);
            } catch(e) {
                body = bodyStr;
            }
        }
        
        document.getElementById('response-body').textContent = 'Loading...';
        
        try {
            const res = await fetch('/api/proxy', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ method, url, body })
            });
            const data = await res.json();
            
            if (data.error) {
                document.getElementById('response-body').textContent = 'Error: ' + data.error;
            } else {
                document.getElementById('res-status').textContent = `Status: ${data.status}`;
                document.getElementById('res-time').textContent = `Time: ${data.time_ms}ms`;
                document.getElementById('res-size').textContent = `Size: ${data.size_bytes}B`;
                
                try {
                    const jsonBody = JSON.parse(data.body);
                    document.getElementById('response-body').textContent = JSON.stringify(jsonBody, null, 2);
                } catch(e) {
                    document.getElementById('response-body').textContent = data.body;
                }
            }
        } catch(err) {
            document.getElementById('response-body').textContent = 'Request failed: ' + err.message;
        }
    });
});
