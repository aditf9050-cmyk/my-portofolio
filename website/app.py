from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    projects = [
        {
            'id': 1,
            'title': 'AI-Powered Business Automation',
            'category': 'AI & Automation',
            'image': 'project1', 
            'description': 'A comprehensive automation suite for a logistics company. Leveraged Python and OpenAI API to automate customer support inquiries and route optimization data processing, reducing manual workload by 40%.',
            'tech_stack': ['Python', 'OpenAI API', 'Flask', 'PostgreSQL']
        },
        {
            'id': 2,
            'title': 'Smart IoT Home System',
            'category': 'IoT & Embedded',
            'image': 'project2',
            'description': 'An integrated IoT solution for smart home energy management. Uses Raspberry Pi and custom sensors to monitor real-time energy consumption and control appliances remotely via a React Native mobile app.',
            'tech_stack': ['Raspberry Pi', 'MQTT', 'React Native', 'Node.js']
        },
        {
            'id': 3,
            'title': 'E-Commerce Analytics Dashboard',
            'category': 'Data Science',
            'image': 'project3',
            'description': 'Interactive dashboard for a retail client to visualize sales trends and customer behavior. Built with React and D3.js frontend, backed by a Python data processing pipeline using Pandas and Scikit-learn for sales forecasting.',
            'tech_stack': ['React', 'D3.js', 'Pandas', 'Scikit-learn']
        }
    ]
    return render_template('index.html', projects=projects)

@app.route('/project/<int:project_id>')
def project_detail(project_id):
    projects = [
        {
            'id': 1,
            'title': 'AI-Powered Business Automation',
            'category': 'AI & Automation',
            'image': 'project1', 
            'description': 'A comprehensive automation suite for a logistics company. Leveraged Python and OpenAI API to automate customer support inquiries and route optimization data processing, reducing manual workload by 40%.',
            'full_description': 'This project aimed to streamline the operations of a mid-sized logistics firm. The core challenge was handling high volumes of customer emails and optimizing delivery routes manually. <br><br> We implemented an AI-driven solution using GPT-4 for natural language processing to categorize and draft responses to customer emails. For logistics, we built a Python-based optimization engine that interfaces with Google Maps API. <br><br> The result was a dramatic increase in efficiency and customer satisfaction scores.',
            'tech_stack': ['Python', 'OpenAI API', 'Flask', 'PostgreSQL', 'Docker', 'Redis']
        },
        {
            'id': 2,
            'title': 'Smart IoT Home System',
            'category': 'IoT & Embedded',
            'image': 'project2',
            'description': 'An integrated IoT solution for smart home energy management. Uses Raspberry Pi and custom sensors to monitor real-time energy consumption and control appliances remotely via a React Native mobile app.',
            'full_description': 'Our Smart IoT Home System is designed to give homeowners complete control over their energy usage. The system consists of custom hardware nodes built on ESP32 microcontrollers that communicate with a central Raspberry Pi hub via MQTT. <br><br> The mobile application, developed in React Native, allows users to set schedules, view real-time consumption graphs, and receive alerts for unusual activity. Security was a top priority, implemented via TLS encryption for all data transmission.',
            'tech_stack': ['Raspberry Pi', 'MQTT', 'React Native', 'Node.js', 'InfluxDB', 'Grafana']
        },
        {
            'id': 3,
            'title': 'E-Commerce Analytics Dashboard',
            'category': 'Data Science',
            'image': 'project3',
            'description': 'Interactive dashboard for a retail client to visualize sales trends and customer behavior. Built with React and D3.js frontend, backed by a Python data processing pipeline using Pandas and Scikit-learn for sales forecasting.',
            'full_description': 'Data is the new oil, but only if it can be refined. This project involved building a data pipeline that ingests raw sales logs from Shopify and processes them into meaningful insights. <br><br> The frontend dashboard features interactive charts allowing deep-dives into product performance by region and season. We also integrated a Machine Learning module using Scikit-learn to predict inventory needs for the upcoming quarter with 85% accuracy.',
            'tech_stack': ['React', 'D3.js', 'Pandas', 'Scikit-learn', 'AWS Lambda', 'Snowflake']
        }
    ]
    project = next((p for p in projects if p['id'] == project_id), None)
    if project:
        return render_template('project.html', project=project)
    return "Project not found", 404

if __name__ == '__main__':
    app.run(debug=True, port=5000)
