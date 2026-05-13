from flask import Flask, jsonify
from routes.convidado_routes import convidado_bp
from routes.auth_routes import auth_bp

app = Flask(__name__)

app.register_blueprint(convidado_bp)
app.register_blueprint(auth_bp)


@app.route("/")
def home():
    return jsonify({
        "mensagem": "API Wedding Pass organizada em camadas"
    })


if __name__ == "__main__":
    app.run(debug=True)