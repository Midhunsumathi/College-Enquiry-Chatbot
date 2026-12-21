
import os
import sqlite3

DB_PATH = os.environ.get("DB_PATH", "college.db")

STARTER_FAQS = [
    (
        "What courses are available?",
        "V.S.B. Engineering College offers the following UG programmes: B.Tech Artificial Intelligence and Data Science, B.E. Mechanical Engineering, B.E. Civil Engineering, B.Tech Computer Science and Business Systems, B.E. Computer and Communication Engineering, B.E. Computer Science and Engineering, B.E. CSE (AI & ML), B.E. Electronics and Communication Engineering, B.E. Electrical and Electronics Engineering, and B.Tech Information Technology. Please visit the official website for current availability."
    ),
    (
        "How can I apply for admission?",
        "Admissions are conducted according to Tamil Nadu Government norms. 65% of seats are filled through Single Window Counselling and 35% through the Consortium of Self-Financing Professional Colleges. Contact the admission office for application guidance."
    ),
    (
        "What is the fee structure?",
        "The official admissions page lists Government Quota UG tuition fees as Rs.55,000 per year for accredited courses and Rs.50,000 per year for non-accredited courses. Management Quota UG fees are Rs.87,000 and Rs.85,000 respectively. PG fees are Rs.30,000 per semester for accredited courses and Rs.25,000 for non-accredited courses. Confirm the current applicable fee with the college."
    ),
    (
        "Are scholarships available?",
        "Yes. V.S.B. Engineering College lists merit scholarships. Students scoring above 190 cutoff marks are eligible for 100% tuition fee waiver and 50% hostel and college bus fee waiver. Students scoring 185 to 189.75 are eligible for 100% tuition fee waiver. Students scoring 180 to 184.75 are eligible for 50% tuition fee waiver. Contact the college for current eligibility and conditions."
    ),
    (
        "Is hostel facility available?",
        "Yes. Separate hostel facilities are available for boys and girls. Facilities include Wi-Fi, recreation hall, multi-gym, indoor games and other student conveniences. Contact the hostel office for availability and fees."
    ),
    (
        "What placement support is provided?",
        "The college placement cell provides aptitude training, technical training, communication and soft skills development, interview preparation, industry interactions and career guidance. Placement opportunities depend on student eligibility and recruitment requirements."
    ),
    (
        "Where is the college located?",
        "V.S.B. Engineering College is located at NH-67, Covai Road, Karudayampalayam Post, Karur - 639111, Tamil Nadu, India."
    ),
    (
        "How can I contact the college?",
        "You can contact V.S.B. Engineering College at +91 9994496212. Address: NH-67, Covai Road, Karudayampalayam Post, Karur - 639111, Tamil Nadu. Official website: https://vsbec.edu.in/"
    ),
    (
        "What departments are available?",
        "The college offers programmes in Artificial Intelligence and Data Science, Civil Engineering, Computer Science and Engineering, Computer Science and Business Systems, Artificial Intelligence and Machine Learning, Computer and Communication Engineering, Electrical and Electronics Engineering, Electronics and Communication Engineering, Information Technology and Mechanical Engineering."
    ),

    # Additional FAQs

    (
        "What are the undergraduate courses?",
        "UG programmes include Artificial Intelligence and Data Science, Mechanical Engineering, Civil Engineering, Computer Science and Business Systems, Computer and Communication Engineering, Computer Science and Engineering, CSE (AI & ML), Electronics and Communication Engineering, Electrical and Electronics Engineering and Information Technology."
    ),
    (
        "What are the postgraduate courses?",
        "The listed PG programmes are M.E. Applied Electronics, M.E. Computer Science and Engineering and M.E. Power System Engineering."
    ),
    (
        "What is the admission eligibility?",
        "For HSC Academic students, the minimum average in Mathematics, Physics and Chemistry is 45% for General Category and 40% for BC, BCM, MBC, DNC, SC, SCA and ST categories, as listed on the official admissions page. Vocational eligibility has separate subject requirements. Please confirm current admission rules with the college."
    ),
    (
        "What is the government quota fee?",
        "The listed Government Quota tuition fee is Rs.55,000 per year for accredited UG courses and Rs.50,000 per year for non-accredited UG courses. PG fees are Rs.30,000 per semester for accredited courses and Rs.25,000 for non-accredited courses. Confirm the current fee with the college."
    ),
    (
        "What is the management quota fee?",
        "The listed Management Quota tuition fee is Rs.87,000 per year for accredited UG courses and Rs.85,000 per year for non-accredited UG courses. PG fees are Rs.30,000 per semester for accredited courses and Rs.25,000 for non-accredited courses. Confirm the current fee with the college."
    ),
    (
        "What hostel facilities are available?",
        "Separate boys and girls hostels are available. Facilities include Wi-Fi, recreation hall, multi-gym, indoor games, telephone facilities and drinking water facilities."
    ),
    (
        "Does the college provide placement training?",
        "Yes. The placement cell provides aptitude, programming, technical, communication, soft skills and interview preparation training. Students also receive career guidance and industry interaction opportunities."
    ),
    (
        "What is the college website?",
        "The official website of V.S.B. Engineering College is https://vsbec.edu.in/"
    ),
    (
        "What is the college phone number?",
        "The official college contact number listed on the website is +91 9994496212."
    ),
    (
        "Does the college offer scholarships?",
        "Yes. Merit scholarships are listed for eligible students based on cutoff marks. Contact the college scholarship section to confirm the latest scholarship rules."
    ),
]


def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    os.makedirs(os.path.dirname(DB_PATH) or ".", exist_ok=True)

    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS faqs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                question TEXT NOT NULL,
                answer TEXT NOT NULL
            )
        """)

        # Insert new FAQs and update existing starter answers.
        for question, answer in STARTER_FAQS:
            existing = conn.execute(
                "SELECT id FROM faqs WHERE question = ?",
                (question,)
            ).fetchone()

            if existing:
                conn.execute(
                    "UPDATE faqs SET answer = ? WHERE id = ?",
                    (answer, existing["id"])
                )
            else:
                conn.execute(
                    "INSERT INTO faqs (question, answer) VALUES (?, ?)",
                    (question, answer)
                )


def get_all_faqs():
    with get_connection() as conn:
        rows = conn.execute(
            "SELECT id, question, answer FROM faqs ORDER BY id DESC"
        ).fetchall()

        return [dict(row) for row in rows]


def add_faq(question, answer):
    with get_connection() as conn:
        conn.execute(
            "INSERT INTO faqs (question, answer) VALUES (?, ?)",
            (question, answer)
        )


def update_faq(faq_id, question, answer):
    with get_connection() as conn:
        conn.execute(
            "UPDATE faqs SET question=?, answer=? WHERE id=?",
            (question, answer, faq_id)
        )


def delete_faq(faq_id):
    with get_connection() as conn:
        conn.execute(
            "DELETE FROM faqs WHERE id=?",
            (faq_id,)
        )
