from flask import Flask, request, jsonify
import requests
from flask_cors import CORS

app = Flask(__name__)
CORS(app)
def geocode(place):
    url = "https://nominatim.openstreetmap.org/search"
    params = {"q": place, "format": "json"}
    res = requests.get(url, params=params).json()
    return float(res[0]["lat"]), float(res[0]["lon"])

@app.route("/route", methods=["POST"])
def route():
    data = request.json
    start = data["start"]
    end = data["end"]

    start_lat, start_lon = geocode(start)
    end_lat, end_lon = geocode(end)

    osrm_url = (
        f"http://router.project-osrm.org/route/v1/driving/"
        f"{start_lon},{start_lat};{end_lon},{end_lat}"
        f"?overview=full&geometries=geojson"
    )

    result = requests.get(osrm_url).json()
    return jsonify(result)

if __name__ == "__main__":
    app.run(debug=True)
