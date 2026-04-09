from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

services = [
    {
        "slug": "facial-treatment",
        "title": "Luxury Facial Treatment",
        "summary": "A rejuvenating skincare ritual designed to restore glow, hydration, and confidence.",
        "duration": "75 min",
        "price": "$180",
        "category": "Beauty",
        "audience": "Busy professionals, skincare-focused clients, and anyone seeking a refined wellness reset.",
        "description": "Our Luxury Facial Treatment is a premium skincare experience tailored to individual skin needs. Combining deep cleansing, exfoliation, hydration, and soothing massage techniques, this session is designed to revive tired skin and deliver a radiant, healthy finish.",
        "highlights": [
            "Personalized skin assessment",
            "Deep cleansing and gentle exfoliation",
            "Hydration-focused mask and serum application",
            "Relaxing facial massage for circulation and glow"
        ]
    },
    {
        "slug": "business-consulting",
        "title": "Executive Business Consulting",
        "summary": "Strategic consulting sessions for founders, executives, and scaling teams seeking clarity and growth.",
        "duration": "90 min",
        "price": "$320",
        "category": "Consulting",
        "audience": "Founders, managers, startup leaders, and service brands preparing for strategic decisions.",
        "description": "Executive Business Consulting is built for decision-makers who need high-level perspective, structured analysis, and practical next steps. Each session covers business challenges, positioning, operations, customer experience, and growth opportunities with a premium advisory approach.",
        "highlights": [
            "Goal-oriented strategic planning",
            "Operational and customer journey review",
            "Brand positioning and offer refinement",
            "Actionable recommendations tailored to your business stage"
        ]
    },
    {
        "slug": "fitness-coaching",
        "title": "Private Fitness Coaching",
        "summary": "One-on-one coaching sessions focused on strength, mobility, and sustainable performance.",
        "duration": "60 min",
        "price": "$140",
        "category": "Wellness",
        "audience": "Clients looking for personalized guidance, lifestyle improvement, and consistent fitness progress.",
        "description": "Private Fitness Coaching provides individualized support for clients who want a focused and professional approach to health and performance. Sessions are customized according to your goals, movement quality, energy levels, and long-term sustainability.",
        "highlights": [
            "Personalized workout planning",
            "Mobility and posture-focused guidance",
            "Progress tracking with realistic milestones",
            "Supportive coaching tailored to your experience level"
        ]
    },
    {
        "slug": "mindset-coaching",
        "title": "Mindset & Leadership Coaching",
        "summary": "Coaching for clarity, confidence, emotional resilience, and leadership presence.",
        "duration": "60 min",
        "price": "$210",
        "category": "Coaching",
        "audience": "Professionals, team leads, and individuals navigating growth, transitions, or high-pressure roles.",
        "description": "This premium coaching session helps clients unlock better decision-making, stronger self-awareness, and more consistent leadership energy. Sessions blend reflection, structure, and practical mindset tools.",
        "highlights": [
            "Personal leadership reflection",
            "Confidence and communication support",
            "Stress and decision-pressure management",
            "Action plan for personal growth"
        ]
    },
    {
        "slug": "nutrition-planning",
        "title": "Personal Nutrition Planning",
        "summary": "A premium nutrition session to simplify healthy habits and align meals with lifestyle goals.",
        "duration": "50 min",
        "price": "$125",
        "category": "Wellness",
        "audience": "Clients seeking balanced nutrition, better routines, and improved daily energy.",
        "description": "Our nutrition planning session offers personalized guidance to help you improve eating habits without unnecessary complexity. Recommendations are practical, realistic, and aligned with your routine and goals.",
        "highlights": [
            "Lifestyle-based nutrition review",
            "Personalized meal strategy suggestions",
            "Sustainable habit-building guidance",
            "Focus on energy, balance, and consistency"
        ]
    },
    {
        "slug": "image-consulting",
        "title": "Personal Image Consulting",
        "summary": "A refined style consultation for personal branding, confidence, and modern presentation.",
        "duration": "70 min",
        "price": "$260",
        "category": "Beauty",
        "audience": "Executives, creatives, and professionals refining their visual presence and style identity.",
        "description": "Personal Image Consulting helps clients align visual presentation with their professional goals and personal brand. This service focuses on confidence, polish, and intentional style choices.",
        "highlights": [
            "Style direction based on goals",
            "Wardrobe and presentation guidance",
            "Personal brand alignment",
            "Confidence-enhancing recommendations"
        ]
    }
]

service_map = {service["slug"]: service for service in services}

staff_members = [
    {
        "name": "Sophia Laurent",
        "role": "Senior Beauty Specialist",
        "expertise": "Advanced skincare, luxury facial rituals, client care",
        "bio": "Sophia brings a refined aesthetic approach and years of experience delivering personalized skincare treatments for discerning clients."
    },
    {
        "name": "Daniel Mercer",
        "role": "Lead Business Consultant",
        "expertise": "Growth strategy, operations, premium service design",
        "bio": "Daniel advises founders and service brands with a practical and strategic perspective shaped by cross-industry consulting work."
    },
    {
        "name": "Ava Bennett",
        "role": "Performance Coach",
        "expertise": "Strength training, mobility, sustainable wellness",
        "bio": "Ava specializes in helping clients build lasting health routines through supportive, measurable coaching."
    },
    {
        "name": "Ethan Clarke",
        "role": "Mindset & Leadership Coach",
        "expertise": "Executive presence, resilience, communication",
        "bio": "Ethan works with ambitious professionals to build confidence, clarity, and calm decision-making under pressure."
    }
]

bookings_data = [
    {"customer_name": "Emma Wilson", "service": "Luxury Facial Treatment", "staff": "Sophia Laurent", "date": "2026-04-14", "time": "10:00", "status": "Pending"},
    {"customer_name": "Liam Carter", "service": "Executive Business Consulting", "staff": "Daniel Mercer", "date": "2026-04-14", "time": "13:30", "status": "Confirmed"},
    {"customer_name": "Olivia Hall", "service": "Private Fitness Coaching", "staff": "Ava Bennett", "date": "2026-04-15", "time": "09:00", "status": "Completed"},
    {"customer_name": "Noah Scott", "service": "Mindset & Leadership Coaching", "staff": "Ethan Clarke", "date": "2026-04-15", "time": "11:00", "status": "Confirmed"},
    {"customer_name": "Charlotte Green", "service": "Personal Nutrition Planning", "staff": "Ava Bennett", "date": "2026-04-16", "time": "15:00", "status": "Pending"},
    {"customer_name": "James Turner", "service": "Personal Image Consulting", "staff": "Sophia Laurent", "date": "2026-04-16", "time": "16:30", "status": "Completed"},
    {"customer_name": "Amelia Young", "service": "Luxury Facial Treatment", "staff": "Sophia Laurent", "date": "2026-04-17", "time": "12:00", "status": "Confirmed"},
    {"customer_name": "Benjamin King", "service": "Executive Business Consulting", "staff": "Daniel Mercer", "date": "2026-04-18", "time": "14:00", "status": "Pending"}
]

feedback_list = [
    {"username": "Grace", "service": "Luxury Facial Treatment", "rating": 5, "content": "Impeccable atmosphere and a truly premium experience from start to finish."},
    {"username": "Ethan", "service": "Executive Business Consulting", "rating": 5, "content": "Clear insights, structured advice, and immediate strategic value."},
    {"username": "Mia", "service": "Private Fitness Coaching", "rating": 4, "content": "Very motivating and tailored to my actual fitness level."},
    {"username": "Lucas", "service": "Mindset & Leadership Coaching", "rating": 5, "content": "Excellent session for improving focus, confidence, and decision quality."},
    {"username": "Sophie", "service": "Personal Image Consulting", "rating": 4, "content": "Professional guidance that helped me refine my presentation and style."},
    {"username": "Henry", "service": "Personal Nutrition Planning", "rating": 5, "content": "Practical recommendations that fit my schedule and goals perfectly."}
]

faqs = [
    {
        "question": "How do I book a service?",
        "answer": "You can book directly from the booking page or from any service detail page using the booking button."
    },
    {
        "question": "Can I choose a preferred staff member?",
        "answer": "Yes, the booking form includes a staff preference field so you can request your preferred specialist."
    },
    {
        "question": "Will I receive a confirmation after booking?",
        "answer": "Yes, after submitting a valid booking form you will be taken to a confirmation page summarizing your appointment."
    },
    {
        "question": "Do you offer premium consultations for businesses?",
        "answer": "Yes, our consulting services are designed for founders, executives, and premium service operators."
    },
    {
        "question": "Can I book multiple services?",
        "answer": "For this demo, bookings are submitted one service at a time, but you may create separate requests for different services."
    },
    {
        "question": "What makes this platform premium?",
        "answer": "Our platform combines trusted specialists, a polished customer experience, transparent service details, and streamlined booking."
    }
]

dashboard_stats = {
    "total_bookings": 248,
    "pending_requests": 19,
    "completed_sessions": 187,
    "new_feedback": 12
}

upcoming_appointments = bookings_data[:4]

top_services = [
    {"name": "Luxury Facial Treatment", "bookings": 62},
    {"name": "Executive Business Consulting", "bookings": 49},
    {"name": "Private Fitness Coaching", "bookings": 43},
    {"name": "Mindset & Leadership Coaching", "bookings": 31}
]


@app.route("/")
def index():
    popular_services = services[:3]
    return render_template("index.html", popular_services=popular_services)


@app.route("/services")
def services_page():
    categories = ["All", "Beauty", "Wellness", "Coaching", "Consulting"]
    return render_template("services.html", services=services, categories=categories)


@app.route("/service/<slug>")
def service_detail(slug):
    service = service_map.get(slug)
    if not service:
        return redirect(url_for("services_page"))
    return render_template("service_detail.html", service=service)


@app.route("/staff")
def staff():
    return render_template("staff.html", staff_members=staff_members)


@app.route("/booking", methods=["GET", "POST"])
def booking():
    error = None
    selected_service = request.args.get("service", "")
    form_data = {
        "full_name": "",
        "email": "",
        "phone": "",
        "service": selected_service,
        "staff_preference": "",
        "booking_date": "",
        "booking_time": "",
        "notes": ""
    }

    if request.method == "POST":
        form_data = {
            "full_name": request.form.get("full_name", "").strip(),
            "email": request.form.get("email", "").strip(),
            "phone": request.form.get("phone", "").strip(),
            "service": request.form.get("service", "").strip(),
            "staff_preference": request.form.get("staff_preference", "").strip(),
            "booking_date": request.form.get("booking_date", "").strip(),
            "booking_time": request.form.get("booking_time", "").strip(),
            "notes": request.form.get("notes", "").strip()
        }

        required_fields = ["full_name", "email", "service", "booking_date", "booking_time"]
        missing = [field for field in required_fields if not form_data[field]]

        if missing:
            error = "Please complete all required fields: full name, email, service, booking date, and booking time."
        else:
            return redirect(url_for(
                "booking_success",
                full_name=form_data["full_name"],
                service=form_data["service"],
                booking_date=form_data["booking_date"],
                booking_time=form_data["booking_time"]
            ))

    return render_template(
        "booking.html",
        services=services,
        staff_members=staff_members,
        error=error,
        form_data=form_data
    )


@app.route("/booking/success")
def booking_success():
    full_name = request.args.get("full_name", "Guest")
    service = request.args.get("service", "Selected Service")
    booking_date = request.args.get("booking_date", "")
    booking_time = request.args.get("booking_time", "")
    return render_template(
        "booking_success.html",
        full_name=full_name,
        service=service,
        booking_date=booking_date,
        booking_time=booking_time
    )


@app.route("/dashboard")
def dashboard():
    return render_template(
        "dashboard.html",
        stats=dashboard_stats,
        upcoming_appointments=upcoming_appointments,
        top_services=top_services
    )


@app.route("/dashboard/bookings")
def dashboard_bookings():
    return render_template("dashboard_bookings.html", bookings=bookings_data)


@app.route("/dashboard/feedback")
def dashboard_feedback():
    return render_template("dashboard_feedback.html", feedback_list=feedback_list)


@app.route("/faq")
def faq():
    return render_template("faq.html", faqs=faqs)


@app.route("/contact", methods=["GET", "POST"])
def contact():
    success = None
    form_data = {"name": "", "email": "", "subject": "", "message": ""}

    if request.method == "POST":
        form_data = {
            "name": request.form.get("name", "").strip(),
            "email": request.form.get("email", "").strip(),
            "subject": request.form.get("subject", "").strip(),
            "message": request.form.get("message", "").strip()
        }
        success = "Your message has been received. Our premium support team will contact you shortly."
        form_data = {"name": "", "email": "", "subject": "", "message": ""}

    return render_template("contact.html", success=success, form_data=form_data)


if __name__ == "__main__":
    app.run(debug=True,port=5004)