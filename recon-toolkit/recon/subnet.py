"""
Модуль subnet: работа с IPv4-подсетями.

Функции:
    ip_to_num(ip) — конвертирует IP-строку в число.
    num_to_ip(num) — конвертирует число в IP-строку.
    subnet_info(inputString) — возвращает информацию о подсети.
"""



#convert ip to numeric value
def ip_to_num(ip):
    a,b,c,d = map(int, ip.split("."))
    return a*(256**3) + b*(256**2) + c*256 + d
#convert numeric value to ip
def num_to_ip(num):
    return f"{(num>>24) & 0xff}.{(num>>16)&0xff}.{(num>>8)&0xff}.{num&0xff}"

def subnet_info(inputString):
    try:
        ip_str, prefix = inputString.split("/")
    except ValueError:
        return {"error": "Ошибка! Не найден адрес, либо префикс маски!"} 
    octets = ip_str.split(".")

    #validate input address
    if not all(c in "0123456789" for c in prefix) or prefix == "": #check for correct mask notation
        return {"error": "Ошибка! Нецифровые символы в префиксе маски"} 
    prefix = int(prefix)
    if prefix > 32: #check for mask range
        return {"error": "Ошибка! Префикс маски должен быть в диапазоне 0-32!"} 
    if len(octets) != 4: #check the number of octets
        return {"error": f"Ошибка! В адресе должно быть 4 октета! Октетов: {len(octets)}"} 
    for octet in octets: #check for correct ocetet notation
        if octet == "":
            return {"error": "Ошибка! Пустой октет!"}
        if not all(c in "0123456789" for c in octet):
            if " " in octet: 
                 return {"error": "Ошибка! Найден пробел внутри октета!"}
            else:
                return {"error": "Ошибка! Найдены нецифровые символы!"} 
        if int(octet) > 255:
            return {"error": "Ошибка! Октет должен быть в диапазоне 0-255!"} 
        if len(octet) > 1 and octet[0] == "0":
            return {"error": "Ошибка! Найдены ведущие нули!"} 

    mask = (0xFFFFFFFF << (32 - prefix)) & 0xFFFFFFFF 
    network_num = ip_to_num(ip_str) & mask
    broadcast_num = network_num | (~mask & 0xFFFFFFFF)
    
    if prefix == 32: 
        first_host = network_num
        last_host = network_num
        hosts = 1
    elif prefix == 31: 
        first_host = network_num
        last_host = broadcast_num
        hosts = 2
    else:
        first_host = network_num + 1
        last_host = broadcast_num - 1 
        hosts = (1 << (32 - prefix)) - 2
    

    return {
        "network": num_to_ip(network_num),
        "broadcast": num_to_ip(broadcast_num),
        "first_host": num_to_ip(first_host), 
        "last_host": num_to_ip(last_host),
        "hosts": hosts
        }

