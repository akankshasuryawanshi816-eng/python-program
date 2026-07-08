from flask import Flask, request, render_template_string

app = Flask(__name__)

student = []

@app.route("/", methods=["GET","POST"])
def home():

    if request.method == "POST":

        data = {
            "name": request.form["name"],
            "roll_no": request.form["roll_no"],
            "branch": request.form["branch"],
            "mobile": request.form["mobile"]
        }

        student.append(data)

    html = """
    <h1>Student Registration System</h1>

    <form method="POST">

    Name:
    <input type="text" name="name"><br><br>

    Roll No:
    <input type="number" name="roll_no"><br><br>

    Branch:
    <select name="branch">
        <option>Computer</option>
        <option>Mechanical</option>
        <option>Civil</option>
        <option>Electrical</option>
    </select><br><br>

    Mobile:
    <input type="number" name="mobile"><br><br>

    <input type="submit" value="Register">

    </form>

    <hr>

    <h2>Registered Students</h2>

    <table border="1">
    <tr>
        <th>Name</th>
        <th>Roll No</th>
        <th>Branch</th>
        <th>Mobile</th>
    </tr>

    {% for p in student %}
    <tr>
        <td>{{p["name"]}}</td>
        <td>{{p["roll_no"]}}</td>
        <td>{{p["branch"]}}</td>
        <td>{{p["mobile"]}}</td>
    </tr>
    {% endfor %}

    </table>
    """

    return render_template_string(html, student=student)


app.run(debug=True)