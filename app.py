from flask import Flask,jsonify
from config import Config, db
from controllers.livro_controller import livro_controller
from controllers.login_controller import login_controller
from models.usuarios_model import Usuarios
from flask_login import LoginManager

app = Flask(__name__)

app.config.from_object(Config)
db.init_app(app)
with app.app_context():
    db.create_all()

login_manager = LoginManager()
login_manager.init_app(app)

@login_manager.user_loader
def load_user(user_id):
    try:
        return db.session.get(Usuarios, int(user_id))
    except Exception:
        return None

@login_manager.unauthorized_handler
def acesso_nao_autorizado():
    return jsonify(erro="Usuário não autenticado"), 401


app.register_blueprint(login_controller, url_prefix='/api/auth')
app.register_blueprint(livro_controller, url_prefix='/api/livros')


if __name__ == '__main__':
    app.run(debug=True)