import requests
import time
import csv
import os

# Configuración
TOKEN = "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJlbWFpbCI6ImdydXBvbHVja3k5NEBnbWFpbC5jb20ifQ.Y1wn0vyLNp2bG4-VZlDL3_vncCYqjz64TwZyAl7g-GI"
ARCHIVO_ENTRADA = "rucs.csv"  # Archivo con los RUCs a validar (uno por línea)
ARCHIVO_SALIDA = "resultados_rucs.csv"
TIEMPO_ESPERA = 1  # Segundos entre consultas


def consultar_ruc(ruc):
    url = f"https://dniruc.apisperu.com/api/v1/ruc/{ruc}?token={TOKEN}"
    try:
        response = requests.get(url)
        if response.status_code == 200:
            data = response.json()
            return {
                'ruc': ruc,
                'razonSocial': data.get('razonSocial', ''),
                'nombreComercial': data.get('nombreComercial', ''),
                'estado': data.get('estado', ''),
                'condicion': data.get('condicion', ''),
                'direccion': data.get('direccion', ''),
                'departamento': data.get('departamento', ''),
                'provincia': data.get('provincia', ''),
                'distrito': data.get('distrito', ''),
                'ubigeo': data.get('ubigeo', ''),
                'error': ''
            }
        else:
            return {
                'ruc': ruc,
                'razonSocial': '',
                'nombreComercial': '',
                'estado': '',
                'condicion': '',
                'direccion': '',
                'departamento': '',
                'provincia': '',
                'distrito': '',
                'ubigeo': '',
                'error': f"Error {response.status_code}"
            }
    except Exception as e:
        return {
            'ruc': ruc,
            'razonSocial': '',
            'nombreComercial': '',
            'estado': '',
            'condicion': '',
            'direccion': '',
            'departamento': '',
            'provincia': '',
            'distrito': '',
            'ubigeo': '',
            'error': str(e)
        }


def main():
    # Leer RUCs del archivo de entrada
    with open(ARCHIVO_ENTRADA, mode='r', encoding='utf-8-sig') as file:
        rucs = [line.strip() for line in file if line.strip()]

    # Procesar RUCs
    resultados = []
    for i, ruc in enumerate(rucs, 1):
        print(f"Procesando {i}/{len(rucs)}: RUC {ruc}")
        resultado = consultar_ruc(ruc)
        resultados.append(resultado)
        time.sleep(TIEMPO_ESPERA)

    # Guardar resultados
    with open(ARCHIVO_SALIDA, mode='w', newline='', encoding='utf-8') as file:
        writer = csv.DictWriter(file, fieldnames=[
            'ruc', 'razonSocial', 'nombreComercial', 'estado', 'condicion',
            'direccion', 'departamento', 'provincia', 'distrito', 'ubigeo', 'error'
        ])
        writer.writeheader()
        writer.writerows(resultados)

    print(f"Proceso completado. Resultados guardados en {ARCHIVO_SALIDA}")


if __name__ == "__main__":
    main()
