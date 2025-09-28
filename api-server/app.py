from flask import Flask, request, jsonify
from flask_cors import CORS

# Import the logic from the service files
from nlp_service import analyze
from social_service import get_trends

app = Flask(__name__)
CORS(app)

# In-memory database to store all reports (citizen + social)
reports_db = []
citizen_report_id_counter = 1

@app.route('/citizen_report', methods=['POST'])
def add_citizen_report():
    global citizen_report_id_counter
    data = request.get_json()
    report = {
        "id": citizen_report_id_counter,
        "source": "citizen",
        "lat": data.get('lat'),
        "lon": data.get('lon'),
        "type": data.get('type'),
        "desc": data.get('desc'),
        "analysis": analyze(data.get('desc', '')) # Analyze the description
    }
    reports_db.append(report)
    citizen_report_id_counter += 1
    return jsonify(report), 201

@app.route('/reports', methods=['GET'])
def get_all_reports():
    # For the demo, we can add trending posts to the main report list
    # In a real app, these would be separate
    all_posts = reports_db + get_trends("cyclone")
    return jsonify(all_posts)

@app.route('/analyze_text', methods=['POST'])
def analyze_text_endpoint():
    data = request.get_json()
    text_to_analyze = data.get('text', '')
    analysis_result = analyze(text_to_analyze)
    return jsonify(analysis_result)
    
@app.route('/trending_posts', methods=['GET'])
def get_trending_posts_endpoint():
    hashtag = request.args.get('hashtag', 'cyclone')
    trends = get_trends(hashtag)
    return jsonify(trends)

if __name__ == '__main__':
    app.run(debug=True, port=5000)