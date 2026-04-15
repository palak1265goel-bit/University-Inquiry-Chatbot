from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

def get_response(user_input):
    user_input = user_input.lower().strip()

    if "admission" in user_input:
        return "Admissions are open from March to July. Apply online via our official website."

    elif "fees" in user_input or "fee structure" in user_input:
        return "The average semester fee is ₹75,000. Scholarships and installment options are available."

    elif "course" in user_input or "program" in user_input:
        return "We offer B.Tech, BBA, MBA, and MCA programs."

    elif "scholarship" in user_input:
        return "We provide merit-based and need-based scholarships."

    elif "hostel" in user_input or "accommodation" in user_input:
        return "Hostel facilities are available with Wi-Fi, mess, and security."

    elif "placement" in user_input:
        return "Top recruiters include Infosys, Wipro, TCS, Amazon."

    elif "library" in user_input:
        return "Library is open from 8 AM to 8 PM."

    elif "canteen" in user_input:
        return "Canteen provides hygienic food."

    elif "location" in user_input:
        return "Located in Dehradun, Uttarakhand."

    elif "contact" in user_input:
        return "Call +91-9876543210 or email admissions@university.edu"

    elif user_input == "":
        return "Please type a question."

    else:
        return "Sorry, I didn’t understand that."

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/get", methods=["POST"])
def chatbot_response():
    data = request.get_json()
    user_input = data.get("message", "")
    response = get_response(user_input)
    return jsonify({"reply": response})

if __name__ == "__main__":
    app.run(debug=True)