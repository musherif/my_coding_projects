from flask import Flask, render_template,request

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("home.html")
@app.route("/students")
def student_registered():
    return render_template("students.html") 

@app.route("/register", methods=["GET", "POST"])
def registration():

    if request.method == "POST":

        student_name = request.form.get("student_name")
        student_class = request.form.get("student_class")

        print(student_name)
        print(student_class)

        return "<h1>Registration request received successfully! further notice to be available soon</h1>"

    return render_template("registration.html")
if __name__ == "__main__":
    app.run(debug=True)
