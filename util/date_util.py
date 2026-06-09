from datetime import datetime
import re


def date_format(data_str: str) -> str:
    data_obj = datetime.strptime(data_str, "%Y-%m-%d %H:%M:%S")
    data_formatada = data_obj.strftime("%H:%M %d/%m/%Y")

    return data_formatada

def verificar_formato_data(texto):
    padrao = r'^\d{2}/\d{2}/\d{4}$'
    
    if re.match(padrao, texto):
        return True
    else:
        return False
    
def converter_data(texto):
    try:
        data = datetime.strptime(texto, '%d/%m/%Y')
        return data.strftime('%Y-%m-%d')
    except ValueError:
        return None