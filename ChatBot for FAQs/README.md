# FAQ Chatbot

This FAQ Chatbot was developed as part of my Artificial Intelligence Internship at CodeAlpha.

It uses Natural Language Processing, TF-IDF and cosine similarity to match a user's question with the most relevant FAQ answer.

## Project Structure

```text
Chatbot_for_FAQs
│
├── app.py
├── templates
│   └── index.html
└── README.md

Steps to Run
1. Open the Project
Open the Chatbot_for_FAQs folder in VS Code.

Make sure the VS Code terminal is opened inside the same folder where app.py is present.

The terminal path should end with:
Chatbot_for_FAQs>
2. Install Required Libraries
Type the following command in the VS Code terminal:
pip install flask scikit-learn
Wait until the installation is complete.
3. Start the Chatbot
In the same terminal, type:
python app.py
When the application starts successfully, the terminal will show:
Running on http://127.0.0.1:5000
4. Open the Chatbot
Open this link in your browser:
http://127.0.0.1:5000
5. Ask a Question
Enter a question in the chatbot and click the Ask button.

Example questions:
How can I place an order?
Can I pay using UPI?
Where is my order?
How long does delivery take?
Can I return a damaged product?
How can I contact customer support?
How the Chatbot Works
1. FAQs and their answers are stored in app.py.
2. The user's question is converted into a numerical vector using TF-IDF.
3. Cosine similarity compares the question with the stored FAQs.
4. The most similar FAQ is selected.
5. The chatbot displays the matching answer.
Technologies Used
- Python
- Flask
- Scikit-learn
- Natural Language Processing
- TF-IDF
- Cosine Similarity
- HTML
- CSS
Stop the Application
To stop the chatbot, go to the VS Code terminal and press:
Ctrl + C
Internship
This project was completed as part of my Artificial Intelligence Internship at CodeAlpha.
