from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        try:
            waktu_kedatangan = float(request.form['kedatangan'])
            waktu_pelayanan = float(request.form['pelayanan'])

            if waktu_kedatangan <= 0 or waktu_pelayanan <= 0:
                return render_template(
                    'index.html',
                    error="Input harus bernilai positif dan tidak boleh nol."
                )

            # Perhitungan M/M/2
            lamda = 1 / waktu_kedatangan
            mu = 1 / waktu_pelayanan
            rho = lamda / (2 * mu)
            W = 1 / (mu - lamda / 2)
            Wq = (lamda ** 2) / (2 * mu * (mu - lamda / 2))

            return render_template(
                'result.html',
                lamda=lamda,
                mu=mu,
                rho=rho,
                W=W,
                Wq=Wq
            )

        except ValueError:
            return render_template(
                'index.html',
                error="Masukkan angka yang valid."
            )

    return render_template('index.html')

if __name__ == '__main__':
    app.run()

