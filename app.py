
from flask import Flask, render_template_string

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html lang="fr">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>MatchMind AI</title>
    <style>
        body {
            background: #0f172a;
            color: white;
            font-family: Arial, sans-serif;
            text-align: center;
            padding: 30px 15px;
        }
        .container {
            max-width: 500px;
            margin: auto;
            background: #1e293b;
            padding: 25px;
            border-radius: 15px;
        }
        h1 { color: #38bdf8; }
        input, select, button {
            width: 100%;
            padding: 12px;
            margin: 10px 0;
            border-radius: 8px;
            border: none;
            box-sizing: border-box;
        }
        button {
            background: #38bdf8;
            color: #0f172a;
            font-weight: bold;
        }
        .note { color: #94a3b8; font-size: 13px; }
    </style>
</head>
<body>
    <div class="container">
        <h1>🧠 MatchMind AI</h1>
        <p>Intelligence sportive et analyse des matchs</p>

        <select>
            <option>Football</option>
            <option>Basketball</option>
            <option>Tennis</option>
            <option>Volleyball</option>
            <option>Baseball</option>
        </select>

        <input type="text" placeholder="Équipe ou joueur 1">
        <input type="text" placeholder="Équipe ou joueur 2">

        <button onclick="alert('Le moteur d’analyse sera connecté prochainement.')">
            ANALYSER LE MATCH
        </button>

        <p class="note">
            Les analyses sont indicatives. Aucune prédiction n’est garantie.
        </p>
    </div>
</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML)

if __name__ == "__main__":
    app.run()
