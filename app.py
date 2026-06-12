from flask import Flask

from routes.auth_routes import auth_bp
from routes.dashboard_routes import dashboard_bp
from routes.paciente_routes import paciente_bp
from routes.cita_routes import cita_bp
from routes.inventario_routes import inventario_bp
from routes.factura_routes import factura_bp
from routes.historia_routes import historia_bp
from routes.reportes_routes import reportes_bp
from flask import Flask
from flask import flash


app = Flask(__name__)

app.secret_key = 'crearvision_secret_key'


# =========================
# BLUEPRINTS
# =========================

app.register_blueprint(auth_bp)
app.register_blueprint(dashboard_bp)
app.register_blueprint(paciente_bp)
app.register_blueprint(cita_bp)
app.register_blueprint(inventario_bp)
app.register_blueprint(factura_bp)
app.register_blueprint(historia_bp)
app.register_blueprint(reportes_bp)
# =========================
# MAIN
# =========================

if __name__ == '__main__':
    app.run(debug=True)