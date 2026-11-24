import base64

cypher_text = "UVpYXVZVQUlCCV5MAGdbAVxVZk0DTwtAbwAKCFZZAVEARA=="
plain_text = "academy{"

payload = base64.b64decode(cypher_text)

result = ""

for i in range(len(plain_text)):
    key = chr(payload[i] ^ ord(plain_text[i]))
    result += key

print(result)
    
#75849303

