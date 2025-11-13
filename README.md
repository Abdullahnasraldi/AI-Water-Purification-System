# AI Water Purification Controller (Windows serial)

## Overview
This project trains a regression model to predict dosing (MAC grams, chemical grams) then sends simple serial commands to an Arduino
that controls a servo valve. It is configured with a default Windows serial port `COM3` — change if needed.

## Files
- dataset.csv (example)
- train_model.py (train RandomForest and save model)
- predict_api.py (Flask app; default SERIAL_PORT='COM3')
- arduino_servo.ino (Arduino sketch listens for 'MOVE <ms>' over serial)

## Run steps (Windows)
1. Install Python deps:
   ```
   pip install -r requirements.txt
   ```
2. Train model:
   ```
   python train_model.py
   ```
3. Connect Arduino and note COM port (Windows Device Manager).
   Edit `predict_api.py` SERIAL_PORT to match (e.g., 'COM4').
4. Run API:
   ```
   python predict_api.py
   ```
5. Send a POST to `http://localhost:5000/predict` with JSON:
   ```json
   {"TDS":250,"pH":7.0,"volume_liters":10}
   ```

## Safety
Calibrate grams-to-duration mapping before real dosing. This example uses a simple mapping for demonstration only.
