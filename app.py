from flask import Flask, render_template



diseases = {

    "diabetes": {
        "description": "Diabetes is a condition that affects how the body regulates blood glucose. It occurs when the body does not produce enough insulin or cannot use insulin effectively.",

        "symptoms": [
            "Increased thirst",
            "Frequent urination",
            "Feeling unusually tired",
            "Blurred vision"
        ],

        "risk_factors": [
            "Family history",
            "Physical inactivity",
            "Certain lifestyle and health factors"
        ],

        "prevention": [
            "Maintain regular physical activity",
            "Choose a balanced diet",
            "Attend recommended health check-ups"
        ]
    },

    "asthma": {
        "description": "Asthma is a long-term condition in which the airways become inflamed and narrowed, sometimes making breathing difficult.",

        "symptoms": [
            "Coughing",
            "Wheezing",
            "Chest tightness",
            "Shortness of breath"
        ],

        "risk_factors": [
            "Family history of asthma",
            "Allergies",
            "Exposure to smoke or air pollution"
        ],

        "prevention": [
            "Identify and manage personal triggers",
            "Avoid exposure to tobacco smoke",
            "Follow a healthcare professional's asthma management plan"
        ]
    },

    "cancer": {
        "description": "Cancer is a group of diseases in which abnormal cells grow uncontrollably and may spread to other parts of the body.",

        "symptoms": [
            "Unexplained changes in the body",
            "Unusual lumps or swelling",
            "Unexplained weight changes",
            "Persistent unusual pain"
        ],

        "risk_factors": [
            "Tobacco use",
            "Certain infections",
            "Family history",
            "Some environmental exposures"
        ],

        "prevention": [
            "Avoid tobacco",
            "Follow recommended screening guidance",
            "Maintain healthy lifestyle habits",
            "Follow recommended vaccination guidance"
        ]
    }

}



app = Flask(__name__)

#static routes
@app.route("/")
def home():
    return render_template("index.html")


@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/feature") 
def features():
    return render_template("feature.html")


@app.route("/topics") 
def topics():
    return render_template("topics.html", all_topics=diseases)

#dynamic route
@app.route("/health/<topic>")
def health_info(topic):
    
    topic_data = diseases.get(topic.lower())

    return render_template(
        "health_info.html",
        selected_topic = topic.title(),
        topic_data = topic_data
    )



if __name__ == "__main__":
    app.run(debug=True)
