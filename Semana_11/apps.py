from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
import pymysql

# Obligatorio para que SQLAlchemy reconozca MySQL sin errores de driver
pymysql.install_as_MySQLdb()

app = Flask(__name__)

# --- 1. CONFIGURACIÓN DE CONEXIÓN A MYSQL ---
# Formato: mysql://usuario:contraseña@servidor/nombre_bd
# En XAMPP por defecto el usuario es 'root' y no hay contraseña
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql://root:@localhost/logicon'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# --- 2. MODELOS DE DATOS (Mapeo de phpMyAdmin) ---
# Los nombres de clases y tablas coinciden con tu ejecución SQL

class Proveedor(db.Model):
    __tablename__ = 'proveedor'
    id_proveedor = db.Column(db.Integer, primary_key=True)
    nombre_empresa = db.Column(db.String(100), nullable=False)
    contacto = db.Column(db.String(100))
    telefono = db.Column(db.String(20))

class Inventario(db.Model):
    __tablename__ = 'inventario'
    id_producto = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    precio = db.Column(db.Float, nullable=False)
    stock = db.Column(db.Integer, nullable=False)
    id_proveedor = db.Column(db.Integer, db.ForeignKey('proveedor.id_proveedor'))

class Cliente(db.Model):
    __tablename__ = 'cliente'
    id_cliente = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    telefono = db.Column(db.String(20))
    email = db.Column(db.String(100))

# --- 3. RUTAS (CONTROLADORES) ---

@app.route('/')
def index():
    # Consultamos los productos (Arroz Flor, Cerveza Club, etc.)
    productos = Inventario.query.all()
    return render_template('productos.html', inventario=productos)

@app.route('/agregar', methods=['POST'])
def agregar():
    # Nombre de función coincide con url_for para evitar BuildError
    nuevo_prod = Inventario(
        nombre=request.form['nombre'],
        precio=float(request.form['precio']),
        stock=int(request.form['stock'])
    )
    db.session.add(nuevo_prod)
    db.session.commit()
    return redirect(url_for('index'))

@app.route('/clientes')
def clientes_view():
    # Consultamos los clientes (Donald Trump, Lady Gaga, etc.)
    lista_clientes = Cliente.query.all()
    return render_template('clientes.html', clientes=lista_clientes)

@app.route('/proveedores')
def proveedores_view():
    # Consultamos proveedores (Piladora Los Rios, etc.)
    lista_prov = Proveedor.query.all()
    return render_template('proveedores.html', proveedores=lista_prov)

if __name__ == '__main__':
    app.run(debug=True)