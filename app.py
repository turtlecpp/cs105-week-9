from flask import Flask, render_template

app = Flask(__name__)

projects = [
    {
        "title": "Tower of Hanoi",
        "tools": "Python, Telegram",
        "description": "A Telegram bot for playing the Tower of Hanoi puzzle. Move all the disks to another peg without placing a larger disk on a smaller one.",
        "url": "https://t.me/rauf_hanoi_bot",
        "link_text": "Open in Telegram",
    },
    {
        "title": "Personal website",
        "tools": "Python, Flask, Jinja, HTML, CSS, JavaScript",
        "description": "A portfolio with separate pages for my bio, projects, and contact links. I used a shared template so the navigation stays consistent across pages.",
    },
    {
        "title": "Unify",
        "description": "A project I worked on with my team.",
        "url": "https://github.com/turtlecpp/Unify",
        "link_text": "View on GitHub",
    },
]


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/projects")
def project_list():
    return render_template("projects.html", projects=projects)


@app.route("/contact")
def contact():
    return render_template("contact.html")
