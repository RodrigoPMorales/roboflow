import cv2
import requests
import json

API_KEY = "2s2wZESxSTGAbff8bQMW"
MODEL = "classificador-celular-computador/1"
IMAGE_PATH = "teste2.jpg"

img = cv2.imread(IMAGE_PATH)

if img is None:
    print("Erro: imagem não encontrada.")
    print("Verifique se o arquivo teste.jpg está na mesma pasta do código.")
    exit()

_, img_encoded = cv2.imencode(".jpg", img)

resposta = requests.post(
    f"https://serverless.roboflow.com/{MODEL}",
    params={"api_key": API_KEY},
    files={"file": img_encoded.tobytes()}
)

print("Status da requisição:", resposta.status_code)

try:
    resultado = resposta.json()
except Exception:
    print("Erro ao converter resposta para JSON.")
    print(resposta.text)
    exit()

print("\nJSON completo retornado pelo Roboflow:")
print(json.dumps(resultado, indent=4, ensure_ascii=False))


def pegar_melhor_classe(resultado):
    if "top" in resultado:
        classe = resultado.get("top")
        confianca = resultado.get("confidence", 0)
        return classe, confianca

    predictions = resultado.get("predictions", [])

    if isinstance(predictions, list) and len(predictions) > 0:
        melhor = max(predictions, key=lambda p: p.get("confidence", 0))
        classe = melhor.get("class")
        confianca = melhor.get("confidence", 0)
        return classe, confianca

    if isinstance(predictions, dict) and len(predictions) > 0:
        melhor_classe = None
        melhor_confianca = 0

        for classe, valor in predictions.items():
            if isinstance(valor, dict):
                confianca = valor.get("confidence", 0)
            else:
                confianca = valor

            if confianca > melhor_confianca:
                melhor_classe = classe
                melhor_confianca = confianca

        return melhor_classe, melhor_confianca

    return None, 0


classe, confianca = pegar_melhor_classe(resultado)

print("\nResultado interpretado:")

if classe is None:
    print("Nenhuma classe encontrada na resposta.")
else:
    print("Classe detectada:", classe)
    print("Confiança:", round(confianca * 100, 2), "%")

    if classe.lower() == "celular":
        print("Ação futura: LED ligado")
    elif classe.lower() == "computador":
        print("Ação futura: LED desligado")
    else:
        print("Classe desconhecida para a lógica do LED.")