import requests
import time

def execute_request(data):
    url = data.get('url')
    method = data.get('method', 'GET')
    headers = data.get('headers', {})
    body = data.get('body')

    start_time = time.time()
    try:
        if method.upper() == 'GET':
            res = requests.get(url, headers=headers, params=body)
        elif method.upper() == 'POST':
            res = requests.post(url, headers=headers, json=body)
        elif method.upper() == 'PUT':
            res = requests.put(url, headers=headers, json=body)
        elif method.upper() == 'DELETE':
            res = requests.delete(url, headers=headers, json=body)
        else:
            res = requests.request(method, url, headers=headers, data=body)
        
        end_time = time.time()
        
        return {
            'status': res.status_code,
            'time_ms': int((end_time - start_time) * 1000),
            'headers': dict(res.headers),
            'body': res.text,
            'size_bytes': len(res.content)
        }
    except Exception as e:
        return {
            'error': str(e)
        }
