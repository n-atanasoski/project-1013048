from flask import Flask, render_template, jsonify, request, make_response
from utils.array_generator import create_array, shuffle_array
from algorithms.bubble_sort import bubble_sort
from algorithms.selection_sort import selection_sort
from algorithms.merge_sort import merge_sort
from algorithms.insertion_sort import insertion_sort
from algorithms.heap_sort import heap_sort
from utils.csv_exporter import generate_csv

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/api/array")
def generate_array():
    size = request.args.get("size", default=100, type=int)

    if size < 2 or size > 100:
        return jsonify({"error": "Invalid array size"}), 400

    array = create_array(size)
    shuffle_array(array)

    return jsonify({"array": array})

@app.route("/api/sort", methods=["POST"])
def sort_array():
    data = request.get_json()
    array = data.get("array")
    algorithm = data.get("algorithm", "bubble")

    algorithms = {"bubble": bubble_sort, "selection": selection_sort, "merge": merge_sort, "insertion": insertion_sort, "heap": heap_sort}

    if algorithm not in algorithms:
        return jsonify({"error": "Invalid algorithm"}), 400

    sorting_function = algorithms[algorithm]

    sorted_array, steps, statistics = sorting_function(array)

    return jsonify({"array": sorted_array, "steps": steps, "statistics": statistics})

@app.route("/api/export", methods=["POST"])
def export_csv():

    data = request.get_json()
    records = data.get("records", [])

    csv_data = generate_csv(records)

    response = make_response(csv_data)
    response.headers["Content-Type"] = "text/csv"
    response.headers["Content-Disposition"] = "attachment; filename=sorting_results.csv"

    return response

if __name__ == "__main__":
    app.run(debug=True)