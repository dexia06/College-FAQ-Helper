
from flask import Flask, render_template, request

app = Flask(__name__)

categories = [
    "Library",
    "Exams",
    "Attendance",
    "Bus Pass",
    "Hostel",
    "Certificates"
]

faq_data = [
    {
        "category": "Library",
        "question": "How can I borrow books from the library?",
        "answer": "Students can borrow books using their valid college ID or library card."
    },
    {
        "category": "Library",
        "question": "What happens if I return a book late?",
        "answer": "Late returns may result in a fine according to library rules."
    },
    {
        "category": "Exams",
        "question": "How can I download my exam timetable?",
        "answer": "Students can check the college website or examination department notice board."
    },
    {
        "category": "Exams",
        "question": "How can I apply for revaluation?",
        "answer": "Students can apply through the examination department within the announced deadline."
    },
    {
        "category": "Attendance",
        "question": "How can I check my attendance percentage?",
        "answer": "Students can check their attendance through their department or college student portal."
    },
    {
        "category": "Attendance",
        "question": "What should I do if my attendance is incorrect?",
        "answer": "Contact the concerned subject faculty or class advisor."
    },
    {
        "category": "Bus Pass",
        "question": "How can I apply for a college bus pass?",
        "answer": "Students can apply through the college transport office."
    },
    {
        "category": "Bus Pass",
        "question": "How can I renew my bus pass?",
        "answer": "Students can contact the transport office for renewal details."
    },
    {
        "category": "Hostel",
        "question": "How can I apply for hostel accommodation?",
        "answer": "Students can contact the college hostel office."
    },
    {
        "category": "Hostel",
        "question": "What facilities are available in the hostel?",
        "answer": "Hostel facilities may include accommodation, dining and study areas."
    },
    {
        "category": "Certificates",
        "question": "How can I apply for a bonafide certificate?",
        "answer": "Students can request a bonafide certificate through the college office."
    },
    {
        "category": "Certificates",
        "question": "How can I get my transfer certificate?",
        "answer": "Students should submit a certificate request to the college administration."
    }
]


@app.route('/')
def home():
    return render_template(
        'index.html',
        page='home',
        categories=categories
    )


@app.route('/faqs')
def faqs():
    search = request.args.get('search', '').strip()
    category = request.args.get('category', 'All')

    filtered_faqs = faq_data

    if category != 'All':
        filtered_faqs = [
            faq for faq in filtered_faqs
            if faq['category'] == category
        ]

    if search:
        filtered_faqs = [
            faq for faq in filtered_faqs
            if search.lower() in faq['question'].lower()
            or search.lower() in faq['answer'].lower()
            or search.lower() in faq['category'].lower()
        ]

    return render_template(
        'index.html',
        page='faqs',
        faqs=filtered_faqs,
        categories=categories,
        search=search,
        selected_category=category
    )


@app.route('/about')
def about():
    return render_template(
        'index.html',
        page='about',
        categories=categories
    )


@app.route('/ask', methods=['POST'])
def ask():
    question = request.form.get('question', '').strip()

    if not question:
        question = "Please enter a question."

    return render_template(
        'index.html',
        page='answer',
        question=question,
        categories=categories
    )


if __name__ == '__main__':
    app.run(debug=True)
