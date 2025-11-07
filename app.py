
from flask import Flask, render_template_string, request
import os

app = Flask(__name__)

# Template HTML cu Bootstrap, fundal imagine Bosch și footer
html_template = """
<!DOCTYPE html>
<html lang="ro">
<head>
    <meta charset="UTF-8">
    <title>Calculator Pierdere de Tact</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
    <style>
        body {
            background: url('/static/bg.jpg') no-repeat center center fixed;
            background-size: cover;
            color: white;
        }
        .overlay {
            background-color: rgba(0, 0, 0, 0.6);
            padding: 20px;
            border-radius: 10px;
            max-width: 500px;
            margin: auto;
            margin-top: 100px;
        }
        footer {
            position: fixed;
            bottom: 10px;
            width: 100%;
            text-align: center;
            color: white;
            font-size: 14px;
        }
    </style>
</head>
<body>
    <div class="overlay">
        <h1 class="text-center">Calculator Pierdere de Tact</h1>
        <form method="post">
            <div class="mb-3">
                <label class="form-label">CT Standard (secunde):</label>
                <input type="text" name="ct_standard" class="form-control" required>
            </div>
            <div class="mb-3">
                <label class="form-label">CT Măsurat (secunde):</label>
                <input type="text" name="ct_masurat" class="form-control" required>
            </div>
            <button type="submit" class="btn btn-light w-100">Calculează</button>
        </form>
        {% if rezultat %}
        <div class="alert alert-info mt-3">
            {% if rezultat.get('eroare') %}
                <p>{{ rezultat.eroare }}</p>
            {% else %}
                <p>Piese/oră (standard): {{ rezultat.pcs_standard }}</p>
                <p>Piese/oră (măsurat): {{ rezultat.pcs_masurat }}</p>
                <p>Diferență piese/oră: {{ rezultat.diferenta_pcs }}</p>
                <p>Pierdere tact (minute): {{ rezultat.pierdere_tact }}</p>
            {% endif %}
        </div>
        {% endif %}
    </div>
    <footer>by csf4clj@bosch</footer>
</body>
</html>
"""

@app.route('/', methods=['GET', 'POST'])
def index():
    rezultat = None
    if request.method == 'POST':
        try:
            ct_standard = float(request.form['ct_standard'])
            ct_masurat = float(request.form['ct_masurat'])
            durata_minute = 60  # Fixăm durata schimbului la 60 minute

            pcs_standard = 3600 / ct_standard
            pcs_masurat = 3600 / ct_masurat
            diferenta_pcs = pcs_standard - pcs_masurat
            pierdere_tact = (ct_masurat - ct_standard) * durata_minute / ct_standard

            rezultat = {
                'pcs_standard': f"{pcs_standard:.2f}",
                'pcs_masurat': f"{pcs_masurat:.2f}",
                'diferenta_pcs': f"{diferenta_pcs:.2f}",
                'pierdere_tact': f"{pierdere_tact:.2f}"
            }
        except ValueError:
            rezultat = {'eroare': 'Introduceți valori numerice valide!'}

    return render_template_string(html_template, rezultat=rezultat)

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)
