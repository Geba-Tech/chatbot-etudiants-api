from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import pymysql

app = FastAPI()

# Configuration du CORS pour autoriser les requêtes venant de n'importe quelle origine
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

def connexion():
    return pymysql.connect(
        host="mysql-tpweb1.alwaysdata.net",
        user="tpweb1",
        password="Atta1412@dt",
        database="tpweb1_tcontact",
        port=3306
    )

@app.get("/")
def accueil():
    return {"message": "API ChatBot des étudiants"}

@app.get("/chat")
def chat(question: str):
    con = connexion()
    curseur = con.cursor()
    q = question.lower()
    reponse = "Je ne comprends pas encore cette question."

    try:
        if "combien" in q and "étudiant" in q:
            curseur.execute("SELECT COUNT(*) FROM etudiants")
            nb = curseur.fetchone()[0]
            reponse = f"Il y a {nb} étudiant(s)."

        elif "liste" in q:
            curseur.execute("SELECT nom, postnom FROM etudiants")
            lignes = curseur.fetchall()
            noms = [f"{l[0]} {l[1]}" for l in lignes]
            reponse = ", ".join(noms)

        elif "âge moyen" in q or "age moyen" in q:
            curseur.execute("SELECT AVG(age) FROM etudiants")
            moyenne = curseur.fetchone()[0]
            reponse = f"L'âge moyen est de {round(moyenne, 2)} ans."

        elif "plus âgé" in q or "plus age" in q:
            curseur.execute("""
                SELECT nom, postnom, age
                FROM etudiants
                ORDER BY age DESC
                LIMIT 1
            """)
            e = curseur.fetchone()
            if e:
                reponse = f"{e[0]} {e[1]} est le plus âgé avec {e[2]} ans."

    finally:
        curseur.close()
        con.close()

    return {
        "question": question,
        "reponse": reponse
    }