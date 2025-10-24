from flask import Flask, request, jsonify, render_template
import requests

app = Flask(__name__)


@app.route('/', methods=['GET'])
def form():
    return render_template('form.html')


@app.route('/api/send-tiktok', methods=['POST'])
def send_tiktok():
    data = request.get_json(silent=True) or request.form.to_dict()

    required_fields = ['name', 'email', 'tiktok', 'phone']
    if not all(field in data and data[field] for field in required_fields):
        return jsonify({'error': 'Missing required fields'}), 400

    print("✅ New application received:", data)

    # You could also save it to a CSV or database here.
    return jsonify({'message': f"Thank you {data['name']}! Your application has been received."}), 200



if __name__ == "__main__":
    app.run(debug=True)

