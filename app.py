from flask import Flask
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///tutorial.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# Definición del modelo
class User(db.Model):
    __tablename__ = 'users'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String, nullable=False)
    email = db.Column(db.String, nullable=False)

    def __repr__(self):
        return f"<user (name='{self.name}', email='{self.email}')>"


# Funcion para iniciar la base de datos
def init_db():
    with app.app_context():
        db.create_all()
        print('Base de datos creada exitosamente')

#-------------------------------------------------------------
# OPERARACIONES CRUD
# Insertar 
def insert_users():
    with app.app_context():
    # creamos un objeto a partir del modelo
    # instanciamos objeto tipo User
        user1 = User(name='John Doe', email='john.doe@example.com')
        user2 = User(name='Jane Doe', email='jane.doe@example.com')
        user3 = User(name='Alice Smith', email='alice.smith@example.com')
    # Adicion de  objetos (registros en la tabla)
        db.session.add(user1)
        db.session.add(user2)
        db.session.add(user3)
    # Consolida los cambios en la base de datos
        db.session.commit()
        print('Usuarios insertados ')

# Consultas a la base de datos
def query_users():
    with app.app_context():
        # consultar todos los registros de la tabla 
        users = User.query.all()
        for item in users:
            print(item)

        # consultas que cumplen cierta condicion
        filtrados = User.query.filter(User.id >= 2).all()
        print("Usuarios filtrados:")
        for item in filtrados:
            print(item)
        
        # consulta  de un solo usuario
        print("Obtener un solo registro:")
        user = User.query.filter_by(id=1).first()
        if user:
            print(user)
        else:
            print("Usuario no encontrado")

# ACTUALIZAR 
def update_user():
    with app.app_context():
        print("\nActualizacion de registro:")
        user = User.query.filter_by(id=1).first()
        if user:
            user.name = "Pepe Perez"
            user.email = "pepe.perez@example.com"
            # consolidar los cambios en la base de datos
            db.session.commit()
            print("Usuario actualizado:", user)
        else:
            print("Usuario no encontrado")
      
# ELIMINAR

def  delete_user():
    with app.app_context():
        print("\nEliminacion de registros:")
        user = User.query.filter_by(id=3).first()
        if user:
            db.session.delete(user)
            # consolida los cambios en la base de datos
            db.session.commit()
            print('Usuario eliminado exitosamente')
        else:
            print('Usuario no encontrado')      



if __name__=="__main__":
    init_db()
    insert_users()
    query_users()
    update_user()
    delete_user()
    
 