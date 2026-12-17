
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
    # Library
    {
        "category": "Library",
        "question": "What are the library working hours?",
        "answer": "Students can check the library notice board for daily opening and closing timings."
    },
    {
        "category": "Library",
        "question": "How can I borrow books from the library?",
        "answer": "Students can borrow books using their valid college ID or library card."
    },
    {
        "category": "Library",
        "question": "How many books can I borrow?",
        "answer": "The number of books allowed depends on the library rules. Contact the librarian for details."
    },
    {
        "category": "Library",
        "question": "What happens if I return a book late?",
        "answer": "Late returns may result in a fine according to library rules."
    },

    # Exams
    {
        "category": "Exams",
        "question": "How can I download my exam timetable?",
        "answer": "Students can check the college website or examination department notice board for the timetable."
    },
    {
        "category": "Exams",
        "question": "Where can I get my hall ticket?",
        "answer": "Students can collect or download their hall ticket through the college examination department."
    },
    {
        "category": "Exams",
        "question": "What should I do if I miss an exam?",
        "answer": "Students should immediately contact the examination department and follow the college examination rules."
    },
    {
        "category": "Exams",
        "question": "How can I apply for revaluation?",
        "answer": "Students can apply for revaluation through the examination department within the announced deadline."
    },

    # Attendance
    {
        "category": "Attendance",
        "question": "How can I check my attendance percentage?",
        "answer": "Students can check their attendance details through their department or college student portal."
    },
    {
        "category": "Attendance",
        "question": "What is the minimum attendance required?",
        "answer": "Students should follow the minimum attendance requirement prescribed by their college and university."
    },
    {
        "category": "Attendance",
        "question": "What should I do if my attendance is incorrect?",
        "answer": "Contact the concerned subject faculty or class advisor to report attendance errors."
    },
    {
        "category": "Attendance",
        "question": "Can I get attendance for medical leave?",
        "answer": "Students should submit valid medical documents and contact their class advisor for applicable attendance rules."
    },

    # Bus Pass
    {
        "category": "Bus Pass",
        "question": "How can I apply for a college bus pass?",
        "answer": "Students can apply for a college bus pass through the college transport office."
    },
    {
        "category": "Bus Pass",
        "question": "What documents are required for a bus pass?",
        "answer": "Students may need their college ID card, passport-size photograph and residential address details."
    },
    {
        "category": "Bus Pass",
        "question": "How can I renew my bus pass?",
        "answer": "Students can contact the transport office and submit the required renewal details."
    },
    {
        "category": "Bus Pass",
        "question": "Can I change my bus route?",
        "answer": "Students should request a route change through the transport office, subject to availability."
    },

    # Hostel
    {
        "category": "Hostel",
        "question": "How can I apply for hostel accommodation?",
        "answer": "Students can contact the college hostel office and complete the hostel admission process."
    },
    {
        "category": "Hostel",
        "question": "What facilities are available in the hostel?",
        "answer": "Hostel facilities may include accommodation, dining, drinking water and study areas. Contact the hostel office for details."
    },
    {
        "category": "Hostel",
        "question": "What are the hostel visiting hours?",
        "answer": "Students should follow the visiting hours and rules announced by the hostel administration."
    },
    {
        "category": "Hostel",
        "question": "How can I pay hostel fees?",
        "answer": "Students can get hostel fee payment details from the hostel office or accounts department."
    },

    # Certificates
    {
        "category": "Certificates",
        "question": "How can I apply for a bonafide certificate?",
        "answer": "Students can request a bonafide certificate through the college office or student section."
    },
    {
        "category": "Certificates",
        "question": "How can I get my transfer certificate?",
        "answer": "Students should submit a transfer certificate request to the college administration and complete the required formalities."
    },
    {
        "category": "Certificates",
        "question": "How can I get my conduct certificate?",
        "answer": "Students can apply for a conduct certificate through the college office."
    },
    {
        "category": "Certificates",
        "question": "How can I get my course completion certificate?",
        "answer": "Students who complete their course can contact the college administration to request their certificate."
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


if __name__ == '__main__':
    app.run(debug=True)
