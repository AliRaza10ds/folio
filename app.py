from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    projects = [
        {
            'name':'Textify',
            'description':'An AI powered model which is designed to extract text from images. Users can upload any image containing printed or handwritten text and the system automatically identifies and converts the text into editable digital format . The extracted text can further be downloaded , translated into multiple languages.',
            'demo_link':'https://ocr-1-f7uu.onrender.com',
            'source_link':'https://github.com/AliRaza10ds/ocr'
        },
        {
            'name':'Globe-Talk',
            'description':'Built an AI powered multilingual assistant capable of understanding and responding in multiple languages communication.this assistant can be integrated into chat applications,websites or customer support platforms to break language barriers and enhance global accessibility',
            'demo_link':'https://chatbot-4zqg.onrender.com',
            'source_link':'https://github.com/AliRaza10ds/Multilingual'
        },
        {
            'name': 'UPI-Chatbot',
            'description': "Built an intelligent chatbot capable of understanding user's upi related queries and generating human-like responses using langchain and openai's GPT models. Integrated tools and prompt templates to enhance contextual conversation and response accuracy.",
            'demo_link': 'https://upi-chatbot-1.onrender.com',
            'source_link': 'https://github.com/AliRaza10ds/upi_chatbot'
        },
        {
            'name': 'Country Funding Predictor',
            'description': "Built a machine learning classification model to predict whether a country needs funding based on socio-economic indicators like health, GDP, and population. Performed data cleaning, feature selection, and exploratory data analysis to identify key factors influencing funding requirements.",
            'demo_link': 'https://country-funding-2.onrender.com',
            'source_link': 'https://github.com/AliRaza10ds/country_funding'
        },
        {
            'name': 'Laptop Price Predictor',
            'description': "Developed a machine learning model using Random Forest Regressor to predict the laptop price based on features such as brand, processor, type, RAM, storage, GPU, and screen size. Performed data cleaning, feature engineering, and exploratory data analysis to enhance model performance.",
            'demo_link': 'https://laptop-price-1.onrender.com',
            'source_link': 'https://github.com/AliRaza10ds/laptop_price'
        },
        {
            'name': 'E-commerce sales dashboard using Power-BI',
            'description': "Incorporated data analysis techniques, specializing in time series analysis to deliver valuable insights, accurate sales forecasting and iterative dashboard creation.",
            'demo_link': 'https://github.com/AliRaza10ds/e-commerce-dashboard',
            'source_link': 'https://github.com/AliRaza10ds/e-commerce-dashboard'
        }
    ]

    return render_template('index.html', projects=projects)

if __name__ == '__main__':
    app.run(host="0.0.0.0",port=5000)