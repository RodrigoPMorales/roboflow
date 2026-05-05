import cv2, requests, serial, time

# ===== CONFIG =====
API_KEY = "2s2wZESxSTGAbff8bQMW"
MODEL = "fiap-lgfiw/3"
PORTA = "COM12"

# conecta Arduino
arduino = serial.Serial(PORTA, 9600)
time.sleep(2)

# lê imagem
img = cv2.imread("teste.jpg")
_, img_encoded = cv2.imencode(".jpg", img)

# inferência
res = requests.post(
    f"https://serverless.roboflow.com/{MODEL}",
    params={"api_key": API_KEY},
    files={"file": img_encoded.tobytes()}
).json()

# pega previsões ordenadas
preds = sorted(res.get("predictions", []), key=lambda p: p["x"])

# monta valor
valor = "".join(str(p["class"]) for p in preds)
print("Valor detectado:", valor)

# ===== REGRA =====
if str(valor) == "celular":
    arduino.write(b'l')
    print("LED LIGADO")
else:
    arduino.write(b'd')
    print("LED DESLIGADO")