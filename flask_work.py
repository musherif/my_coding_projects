from flask import Flask
app = Flask(__name__)
cart = {}
available_store = [
    {"jean":5000},
    {"shot":6000},
    {"bet":900}
]
@app.route("/")
def home():
    return """ <h1>welcome to my page </h1>"""
@app.route("/product")
def position():
    for each in available_store:
        if each in available_store:
            cart[each] = available_store[each]
        return """ 
        <ol>
            <li> aliu </li>
            <li> sheriff </>
        <ol>
        """
if __name__ == "__main__":
    app.run(debug= True)
