from flask import Flask,jsonify, request

app= Flask(__name__)

#Repositorio tempora de datos
#Esto no representa persistencia de datos

libros = {
    101: {
        "id" : 101, "titulo": "Clean Code", "autor":"Robert C. Martin", "Disponible": True},
    102:{
        "id" : 102, "titulo": "Arquitecture Patterns", "autor":"Gof", "Disponible": True},
    103:{
        "id" : 103, "titulo": "Python Crash", "autor": "Eric matthes", "Disponible": False},
        }

@app.get("/")
def inicio():
    return jsonify(
        {
            "mensaje": "API rest de biblioteca Universitaria",
            "version": "1.0",
            "endpoints": [
                "GET /libros"
                "GET /libros/<id>",
                "POST /libros",
                "PUT /libros/<id>",
                "DELETE /libros/<id>"
            ]
        }
    )
@app.get("/libros")
def obtener_libros():
    return jsonify(list(libros.values()))

@app.get("/libros/<int:id>")

if __name__ =="__main__":
    app.run(debug=True)