import urllib.request

with urllib.request.urlopen("http://localhost:5010/", timeout=2) as response:
    assert response.status == 200, "Niepoprawny status HTTP"
print("HTTP: OK")
