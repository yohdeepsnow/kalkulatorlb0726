from flask import Flask, render_template, request, jsonify

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/calculate", methods=["POST"])
def calculate():
    data = request.get_json()
    expression = data.get("expression", "")

    try:
        # Hidup kurang menantang tanpa Pyjail😂
        blacklist = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
        if any(c in blacklist for c in expression):
            return jsonify({"error": "Invalid characters in expression"}), 400

        if not expression.strip():
            return jsonify({"error": "Empty expression"}), 400

        result = eval(expression)
        
        if isinstance(result, float):
            if result == int(result):
                result = int(result)
            else:
                result = round(result, 10)

        return jsonify({"result": str(result)})

    except ZeroDivisionError:
        return jsonify({"error": "Cannot divide by zero"}), 400
    except Exception:
        return jsonify({"error": "Invalid expression"}), 400


if __name__ == "__main__":
    app.run(port=6767)
