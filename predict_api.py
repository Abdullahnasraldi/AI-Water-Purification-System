# predict_api.py (Windows serial default COM3)
from flask import Flask, request, jsonify
import joblib, time, serial

app = Flask(__name__)
model = joblib.load('dosage_model.joblib') if __name__ != '__main__' else None

SERIAL_PORT = 'COM3'  # Default for Windows; change to your COM port (e.g., 'COM4')
BAUD = 115200

def open_serial():
    try:
        ser = serial.Serial(SERIAL_PORT, BAUD, timeout=2)
        time.sleep(2)  # allow Arduino to reset
        return ser
    except Exception as e:
        print('Serial not available:', e)
        return None

def send_servo_command(ser, duration_ms):
    if ser is None:
        print('Serial not available; skipping servo command')
        return False
    cmd = f'MOVE {int(duration_ms)}\n'
    ser.write(cmd.encode())
    return True

@app.route('/predict', methods=['POST'])
def predict():
    global model
    if model is None:
        model = joblib.load('dosage_model.joblib')
    data = request.json
    TDS = float(data.get('TDS',0))
    pH = float(data.get('pH',7.0))
    volume = float(data.get('volume_liters',1.0))
    X = [[TDS,pH,volume]]
    pred = model.predict(X)[0].tolist()
    mac_grams, chem_grams = pred[0], pred[1]
    # Example mapping: 1 gram -> 100 ms; calibrate experimentally
    duration_ms = max(100, int((mac_grams + chem_grams) * 100))
    ser = open_serial()
    ok = send_servo_command(ser, duration_ms)
    if ser: ser.close()
    return jsonify({'mac_grams':mac_grams, 'chemical_grams':chem_grams, 'servo_sent': ok})

if __name__ == '__main__':
    # ensure model exists
    import joblib
    model = joblib.load('dosage_model.joblib')
    app.run(host='0.0.0.0', port=5000)
