
from flask import Flask, render_template, request

app = Flask(__name__)

faq_data = [
    {
        "category": "Admissions",
        "question": "How can I apply for admission?",
        "answer": "Students can apply for admission through the college admission office or official admission portal."
    },
    {
        "category": "Admissions",
        "question": "What documents are required for admission?",
        "answer": "Students need their 10th and 12th mark sheets, transfer certificate, community certificate and passport-size photographs."
    },
    {
        "category": "Fees",
        "question": "How can I pay my college fees?",
        "answer": "College fees can be paid through the accounts office or the available online payment facility."
    },
    {
        "category": "Fees",
        "question": "Can I pay fees in installments?",
        "answer": "For installment details, students should contact the college accounts office."
    },
    {
        "category": "Courses",
        "question": "What courses are available?",
        "answer": "The college offers various undergraduate and postgraduate courses. Contact the admission office for the current course list."
    },
    {
        "category": "Courses",
        "question": "How can I get course details?",
        "answer": "Students can get course information from the respective department or college office."
    },
    {
        "category": "Hostel",
        "question": "Is hostel accommodation available?",
        "answer": "Students can contact the college hostel office to know about accommodation availability."
    },
    {
        "category": "Hostel",
        "question": "What are the hostel facilities?",
        "answer": "For details about food, accommodation and other facilities, contact the hostel administration."
    },
    {
        "category": "Placements",
        "question": "Does the college provide placement training?",
        "answer": "Students can contact the placement cell for information about placement training and career guidance."
    },
    {
        "category": "Placements",
        "question": "How can I attend campus interviews?",
        "answer": "Eligible students can register for campus placement activities through the placement department."
    }
]

categories = ["Admissions", "Fees", "Courses", "Hostel", "Placements"]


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
