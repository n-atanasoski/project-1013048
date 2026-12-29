import csv
import io

def generate_csv(records: list):
    output = io.StringIO()
    writer = csv.writer(output)

    writer.writerow(["algorithm", "array size", "execution time (ms)", "iterations"])

    for record in records:
        writer.writerow([record["algorithm"], record["array_size"], record["execution_time"], record["iterations"]])

    return output.getvalue()