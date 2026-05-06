from flask import Flask
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///biblioteca.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)

libro_genero = db.Table(
    "libro_genero",
    db.Column("libro_id", db.Integer, db.ForeignKey("libros.id"), primary_key=True),
    db.Column("genero_id", db.Integer, db.ForeignKey("generos.id"), primary_key=True)
)

class Autor(db.Model):
    __tablename__ = "autores"

    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    nacionalidad = db.Column(db.String(100), nullable=False)
    libros = db.relationship("Libro", back_populates="autor", cascade="all, delete-orphan")

    def __repr__(self):
        return f"Autor: {self.nombre} - Nacionalidad: {self.nacionalidad}"

class Libro(db.Model):
    __tablename__ = "libros"

    id = db.Column(db.Integer, primary_key=True)
    titulo = db.Column(db.String(200), nullable=False)
    anio = db.Column(db.Integer, nullable=False)
    autor_id = db.Column(db.Integer, db.ForeignKey("autores.id"), nullable=False)
    autor = db.relationship("Autor", back_populates="libros")
    generos = db.relationship("Genero", secondary=libro_genero, back_populates="libros")

    def __repr__(self):
        return f"Libro: {self.titulo} ({self.anio}) - Autor: {self.autor.nombre}"

class Genero(db.Model):
    __tablename__ = "generos"

    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    libros = db.relationship("Libro", secondary=libro_genero, back_populates="generos")

    def __repr__(self):
        return f"Genero: {self.nombre}"

def init_db():
    with app.app_context():
        db.create_all()
        print("Base de datos creada satisfactoriamente")

def insertar_datos():
    with app.app_context():
        if Autor.query.first():
            print("Datos ya existentes, omitiendo insercion")
            return

        a1 = Autor(nombre="Gabriel Garcia Marquez", nacionalidad="Colombiana")
        a2 = Autor(nombre="Franklin Mendoza", nacionalidad="Boliviana")
        a3 = Autor(nombre="Isaac Asimov", nacionalidad="Estadounidense")

        g1 = Genero(nombre="Tecnología")
        g2 = Genero(nombre="Matemáticas")
        g3 = Genero(nombre="Ficción")
        g4 = Genero(nombre="Lenguaje")

        l1 = Libro(titulo="Cien anios de soledad", anio=1967, autor=a1)
        l2 = Libro(titulo="El amor en los tiempos del colera", anio=1985, autor=a1)
        l3 = Libro(titulo="Sistemas de Informacion", anio=2024, autor=a2)
        l4 = Libro(titulo="Fundacion", anio=1951, autor=a3)
        l5 = Libro(titulo="Yo Robot", anio=1950, autor=a3)

        l1.generos.extend([g1, g3])
        l2.generos.extend([g1, g3])
        l3.generos.extend([g4, g2])
        l4.generos.extend([g1, g2])
        l5.generos.extend([g1, g2])

        db.session.add_all([a1, a2, a3, g1, g2, g3, g4, l1, l2, l3, l4, l5])
        db.session.commit()
        print("Datos insertados correctamente")


def consultar_datos():
    with app.app_context():
        print("\n Autores y sus libros")
        autores = Autor.query.all()
        for autor in autores:
            print(f"\n{autor}")
            for libro in autor.libros:
                print(f"  - {libro.titulo} ({libro.anio})")

        print("\n Generos y sus libros")
        generos = Genero.query.all()
        for genero in generos:
            print(f"\n{genero}")
            for libro in genero.libros:
                print(f"  - {libro.titulo} ({libro.anio})")


def actualizar_datos():
    with app.app_context():
        print("\n Actualizando titulo del libro")
        libro = Libro.query.filter_by(id=3).first()
        if libro:
            print(f"Titulo anterior: {libro.titulo}")
            libro.titulo = "Sistemas de Informacion y Bases de Datos"
            db.session.commit()
            print(f"Titulo actualizado: {libro.titulo}")
        else:
            print("Libro no encontrado")


def eliminar_datos():
    with app.app_context():
        print("\nEliminando autor en cascada")
        autor = Autor.query.filter_by(id=3).first()
        if autor:
            print(f"Eliminando a: {autor.nombre} y sus libros")
            db.session.delete(autor)
            db.session.commit()
            print("Autor y sus libros eliminados correctamente")
        else:
            print("Autor no encontrado")


if __name__ == "__main__":
    #init_db()
    #insertar_datos()
    #consultar_datos()
    #actualizar_datos()
    eliminar_datos()

