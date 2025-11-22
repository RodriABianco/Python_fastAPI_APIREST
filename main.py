
from typing import List, Optional
import uuid
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

#Inicializamos una variable donde tendra todas las caracteristicas de un API REST  
app = FastAPI()

# definimos la plantilla 
class Curso(BaseModel):
    id: Optional[str] = None
    nombre: str
    descripcion: Optional[str]=None
    nivel: str
    duracion: int


#simulamos una base de datos 
cursos_db = []

#CRUO: Read (lectura) GET ALL: leeremos todos  los cursos que haya en la db

@app.get("/cursos/", response_model=List[Curso])
def obtener_cursos():
    return cursos_db
#CRUO Create (escribir) POST: agregamos un nuevo recurso a nuestra base de datos 

@app.post("/cursos/", response_model=Curso)
def crear_curso(curso:Curso):
    curso.id = str(uuid.uuid4()) # Usamos UUID para generar un ID unico irrepetible
    cursos_db.append(curso)
    return curso

#CRUO: Read(lectura) GET(individual): leeremos el curso que coincide con el ID que pidamos
@app.get("/cursos/{curso_id}",response_model=Curso)
def obtener_curso(curso_id:str):
    curso = next((curso for curso in cursos_db if curso.id == curso_id),None)# con next tomamos la primera coincidencia del array devuelta 
    if curso is None:
        raise HTTPException(status_code=404,detail="Curso no encontrado")
    return curso

#CRUO: Update(Actualizar/Modificar)PUT: Modificaremos un recurso que el ID que mandamos
@app.put("/cursos/{curso_id}",response_model=Curso)
def actualizar_curso(curso_id:str,curso_actualizado:Curso):
    curso = next((curso for curso in cursos_db if curso.id == curso_id),None)# con next tomamos la primera coincidencia del array devuelta 
    if curso is None:
        raise HTTPException(status_code=404,detail="Curso no encontrado")
    curso_actualizado.id = curso_id
    index = cursos_db.index(curso)#Buscamos el indice exacto donde esta el curso en nuestra lista (DB)
    cursos_db[index] = curso_actualizado 
    return curso_actualizado

# CRUD: Delete(Borrado/baja) DELETE: Eliminamos un recurso que coincida con el ID que mandamos 
@app.delete("/cursos/{curso_id}",response_model=Curso)
def eliminar_curso(curso_id:str):
    curso = next((curso for curso in cursos_db if curso.id == curso_id),None)# con next tomamos la primera coincidencia del array devuelta 
    if curso is None:
        raise HTTPException(status_code=404,detail="Curso no encontrado")
    cursos_db.remove(curso)
    return curso