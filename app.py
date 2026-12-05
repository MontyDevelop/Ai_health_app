from flask import Flask, render_template


diseases = {
    "diabetes": "Diabetes is a chronic condition that affects how your body turns food into energy. It occurs when your body either doesn't make enough insulin or can't use it properly, leading to high blood sugar levels. This condition can cause serious health problems over time, such as heart disease, vision loss, and kidney disease",
    "asthma": "Asthma is a chronic condition where the airways in the lungs become inflamed, narrow, and produce excess mucus, making it harder to breathe. Symptoms can include coughing, wheezing, chest tightness, and shortness of breath, often triggered by allergens, exercise, or environmental factors. While there’s no cure, proper management—through medication, lifestyle adjustments, and avoiding triggers—can help people live active, healthy lives.",
    "cancer": "Cancer is a disease where some of the body's cells grow uncontrollably and spread to other parts of the body. It can start almost anywhere in the human body."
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
    
    description = diseases.get(topic.lower())

    return render_template(
        "health_info.html",
        selected_topic = topic.title(),
        topic_description = description
    )



if __name__ == "__main__":
    app.run(debug=True)
