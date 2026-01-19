from flask import Flask, render_template

app = Flask(__name__)

PROFILE = {
    "name": "Gabriel Garcia",
    "role": "Desenvolvedor Back-End | Python • Flask • FastAPI • IA • YOLOv8",
    "location": "Bauru/SP",
    "github": "https://github.com/ggcarv31",
    "linkedin": "https://www.linkedin.com/in/gabriel-garcia-a88765351/",
    "bio": (
    "Estudante de Ciência da Computação (Unisagrado) com foco em Back-End e IA aplicada. "
    "Desenvolvo APIs, aplicações web e mobile com Python, Flask e FastAPI, além de "
    "projetos de visão computacional utilizando YOLOv8 e OpenCV. "
    "Busco minha primeira oportunidade como Desenvolvedor Júnior ou Analista de Suporte, "
    "com objetivo de contribuir com soluções eficientes e evoluir profissionalmente."
    )
}

PROJECTS = [
    {
        "title": "YOLO-PLACAS",
        "tag": "Visão Computacional • YOLOv8 • OCR",
        "desc": "Detecção e leitura automática de placas: YOLOv8 para detecção, OCR via Plate Recognizer, web app em Flask e persistência em SQLite.",
        "links": {
            "GitHub": "https://github.com/ggcarv31/yolo-placas",
        }
    },
    {
        "title": "Cardápio-Backend",
        "tag": "Back-End • Flask • Firebase",
        "desc": "API para gestão de cardápios com autenticação Firebase, CRUD de itens e SQLite. Estrutura modular com foco em boas práticas.",
        "links": {
            "GitHub": "https://github.com/ggcarv31",
        }
    },
    {
        "title": "Food-Calories-Frontend",
        "tag": "Mobile • Kivy/KivyMD • FastAPI",
        "desc": "Front-end mobile para medição/estimativa de calorias, UI em Kivy/KivyMD e integração com servidor FastAPI.",
        "links": {
            "GitHub": "https://github.com/ggcarv31",
        }
    },
]

@app.get("/")
def home():
    return render_template("index.html", profile=PROFILE, projects=PROJECTS)

if __name__ == "__main__":
    app.run(debug=True)
