from flask import Flask, render_template, request
import joblib
import numpy as np

# 1. Inisialisasi Flask
app = Flask(__name__)

# 2. Load model stunting
try:
    model_stunting = joblib.load('model_knn_stunting.pkl')
    scaler_stunting = joblib.load('scaler.pkl')
    print("Model Stunting & Scaler berhasil dimuat.")
except Exception as e:
    print(f"Error memuat model stunting: {e}")

# 3. Load model obesitas
try:
    model_obesity  = joblib.load('model_knn_obesity.pkl')
    scaler_obesity = joblib.load('scaler_obesity.pkl')
    print("Model Obesitas & Scaler berhasil dimuat.")
except Exception as e:
    print(f"Error memuat model obesitas: {e}")

# ─────────────────────────────────────────
# 4. Route halaman utama (landing page)
# ─────────────────────────────────────────
@app.route('/')
def home():
    return render_template('landing.html')

# ─────────────────────────────────────────
# 5. Route prediksi STUNTING
# ─────────────────────────────────────────
@app.route('/predict', methods=['GET', 'POST'])
def predict():
    if request.method == 'GET':
        return render_template('index.html')

    try:
        umur     = float(request.form['umur'])
        jk_input = request.form['jenis_kelamin']
        tinggi   = float(request.form['tinggi'])

        # Konversi jenis kelamin: laki-laki=1, perempuan=0
        jk = 1 if jk_input == 'laki-laki' else 0

        fitur_raw    = np.array([[umur, jk, tinggi]])
        fitur_scaled = scaler_stunting.transform(fitur_raw)

        prediksi    = model_stunting.predict(fitur_scaled)
        angka_hasil = int(prediksi[0])

        status_map = {
            0: "Normal",
            1: "Sangat Pendek",
            2: "Pendek",
            3: "Tinggi"
        }
        hasil_teks = status_map.get(angka_hasil, f"Kode: {angka_hasil}")

        return render_template('index.html',
                               prediction_text=hasil_teks)
    except Exception as e:
        return render_template('index.html',
                               prediction_text=f'Error: {str(e)}')

# ─────────────────────────────────────────
# 6. Route prediksi OBESITAS
# ─────────────────────────────────────────
@app.route('/predict-obesity', methods=['GET', 'POST'])
def predict_obesity():
    if request.method == 'GET':
        return render_template('predict_obesity.html')

    try:
        umur   = float(request.form['umur'])
        gender = request.form['gender']   # diambil tapi tidak masuk model
        tinggi = float(request.form['tinggi'])
        berat  = float(request.form['berat'])

        # Hitung BMI otomatis
        bmi = berat / ((tinggi / 100) ** 2)

        # 4 fitur sesuai training: Age, Height, Weight, BMI
        fitur_raw    = np.array([[umur, tinggi, berat, bmi]], dtype=float)
        fitur_scaled = scaler_obesity.transform(fitur_raw)

        prediksi    = model_obesity.predict(fitur_scaled)
        angka_hasil = int(prediksi[0])

        status_map = {
            0: 'Normal Weight',
            1: 'Obese',
            2: 'Overweight',
            3: 'Underweight',
        }
        hasil_teks = status_map.get(angka_hasil, f'Kode: {angka_hasil}')

        return render_template('predict_obesity.html',
                               prediction_text=hasil_teks)
    except Exception as e:
        return render_template('predict_obesity.html',
                               prediction_text=f'Error: {str(e)}')

# ─────────────────────────────────────────
# 7. Run aplikasi
# ─────────────────────────────────────────
if __name__ == "__main__":
    app.run(debug=True)