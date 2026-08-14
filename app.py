# ========================================
<<<<<<< HEAD
# KAVACH PRO
=======
# KAVACH PRO / PASSWORDSHIELD PRO
>>>>>>> 190d231e31b36d3987a34c9ac1a71bfabbb71af7
# app.py
# ========================================

import os

from flask import (
    Flask,
    render_template,
    request,
    jsonify,
    session,
    make_response
)

from dotenv import load_dotenv


# ========================================
# FLASK CONFIGURATION
# ========================================

app = Flask(__name__)

app.secret_key = "kavach-pro-secret-key"


# ========================================
<<<<<<< HEAD
# ENVIRONMENT VARIABLES
=======
# GEMINI CONFIGURATION
>>>>>>> 190d231e31b36d3987a34c9ac1a71bfabbb71af7
# ========================================

load_dotenv()

<<<<<<< HEAD
=======
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if GEMINI_API_KEY:
    print("Gemini API key loaded successfully.")
else:
    print("WARNING: GEMINI_API_KEY not found.")

>>>>>>> 190d231e31b36d3987a34c9ac1a71bfabbb71af7

# ========================================
# PROJECT MODULES
# ========================================

from strength_checker import check_password_strength
from entropy import calculate_entropy
from crack_time import estimate_crack_time
from breach_checker import check_breach
<<<<<<< HEAD

=======
>>>>>>> 190d231e31b36d3987a34c9ac1a71bfabbb71af7
from ai_advisor import generate_security_report

from database import (
    create_table,
    save_result,
    total_checks,
    strong_passwords,
    medium_passwords,
    weak_passwords,
    breached_passwords,
    average_entropy
)


# ========================================
<<<<<<< HEAD
# DATABASE INITIALIZATION
=======
# DATABASE
>>>>>>> 190d231e31b36d3987a34c9ac1a71bfabbb71af7
# ========================================

create_table()


# ========================================
# HOME
# ========================================

@app.route("/")
def home():

    return render_template(
        "index.html"
    )


# ========================================
# PASSWORD CHECKER
# ========================================

@app.route("/checker")
def checker():

    return render_template(
        "checker.html"
    )


# ========================================
# AI SECURITY ADVISOR PAGE
# ========================================

@app.route("/ai-advisor")
def ai_advisor():

    ai_report = session.get(
        "ai_report"
    )

    response = make_response(
        render_template(
            "ai_advisor.html",
            ai_report=ai_report
        )
    )

<<<<<<< HEAD
    # Prevent browser caching of
    # previous AI reports.

    response.headers[
        "Cache-Control"
    ] = (
=======
    # Prevent old report from browser cache
    response.headers["Cache-Control"] = (
>>>>>>> 190d231e31b36d3987a34c9ac1a71bfabbb71af7
        "no-store, no-cache, "
        "must-revalidate, max-age=0"
    )

<<<<<<< HEAD
    response.headers[
        "Pragma"
    ] = "no-cache"

    response.headers[
        "Expires"
    ] = "0"
=======
    response.headers["Pragma"] = "no-cache"
    response.headers["Expires"] = "0"
>>>>>>> 190d231e31b36d3987a34c9ac1a71bfabbb71af7

    return response


# ========================================
# DASHBOARD
# ========================================

@app.route("/dashboard")
def dashboard():

    return render_template(
        "dashboard.html",
<<<<<<< HEAD

        total=total_checks(),

        strong=strong_passwords(),

        medium=medium_passwords(),

        weak=weak_passwords(),

        breached=breached_passwords(),

=======
        total=total_checks(),
        strong=strong_passwords(),
        medium=medium_passwords(),
        weak=weak_passwords(),
        breached=breached_passwords(),
>>>>>>> 190d231e31b36d3987a34c9ac1a71bfabbb71af7
        entropy=average_entropy()
    )


# ========================================
# INFORMATION PAGES
# ========================================

@app.route("/grade-info")
def grade_info():

    return render_template(
        "grade_info.html"
    )


@app.route("/entropy-info")
def entropy_info():

    return render_template(
        "entropy_info.html"
    )


@app.route("/cracktime-info")
def cracktime_info():

    return render_template(
        "cracktime_info.html"
    )


@app.route("/breach-info")
def breach_info():

    return render_template(
        "breach_info.html"
    )


# ========================================
# DASHBOARD API
# ========================================

@app.route("/api/stats")
def api_stats():

    return jsonify({

<<<<<<< HEAD
        "total": total_checks(),

        "strong": strong_passwords(),

        "medium": medium_passwords(),

        "weak": weak_passwords(),

        "breached": breached_passwords(),

        "entropy": average_entropy()
=======
        "total":
            total_checks(),

        "strong":
            strong_passwords(),

        "medium":
            medium_passwords(),

        "weak":
            weak_passwords(),

        "breached":
            breached_passwords(),

        "entropy":
            average_entropy()
>>>>>>> 190d231e31b36d3987a34c9ac1a71bfabbb71af7

    })


# ========================================
# CLEAR AI REPORT
# ========================================

@app.route(
    "/api/clear-ai-report",
    methods=["POST"]
)
def clear_ai_report():

    print(
        "CLEARING PREVIOUS AI REPORT"
    )

    session.pop(
        "ai_report",
        None
    )

    session.modified = True

    return jsonify({

        "success": True,

        "message":
            "Previous AI report cleared."

    })


# ========================================
# PASSWORD CHECK API
# ========================================

@app.route(
    "/check",
    methods=["POST"]
)
def check():

    print(
        "CHECK ROUTE CALLED"
    )

    try:

        data = request.get_json()

<<<<<<< HEAD

        # ========================================
        # VALIDATE REQUEST
        # ========================================

=======
>>>>>>> 190d231e31b36d3987a34c9ac1a71bfabbb71af7
        if not data:

            return jsonify({

                "error":
                    "No data received."

            }), 400


        password = data.get(
            "password",
            ""
        ).strip()


        # ========================================
        # EMPTY PASSWORD
        # ========================================

        if password == "":

<<<<<<< HEAD
=======
            # Clear previous AI report
>>>>>>> 190d231e31b36d3987a34c9ac1a71bfabbb71af7
            session.pop(
                "ai_report",
                None
            )

            session.modified = True

            return jsonify({

                "score": 0,

                "grade": "--",

                "strength":
                    "Empty Password",

                "entropy": 0,

<<<<<<< HEAD
                "crack_time": "--",

                "breach": False,

                "breach_count": 0,

                "suggestions": [

                    "Please enter a password."

=======
                "crack_time":
                    "--",

                "breach":
                    False,

                "breach_count":
                    0,

                "suggestions": [
                    "Please enter a password."
>>>>>>> 190d231e31b36d3987a34c9ac1a71bfabbb71af7
                ]

            })


        # ========================================
        # PASSWORD STRENGTH
        # ========================================

        score, strength, suggestions = \
            check_password_strength(
                password
            )


        # ========================================
        # ENTROPY
        # ========================================

        entropy = calculate_entropy(
            password
        )


        # ========================================
        # CRACK TIME
        # ========================================

        crack_time = estimate_crack_time(
            entropy
        )


        # ========================================
        # BREACH CHECK
        # ========================================

        breached, breach_count = \
            check_breach(
                password
            )


        # ========================================
        # BREACH WARNING
        # ========================================

        if breached:

            suggestions.insert(
<<<<<<< HEAD

                0,

                "⚠ This password has appeared "
                "in previous data breaches. "
                "Change it immediately."

=======
                0,
                "⚠ This password has appeared "
                "in previous data breaches. "
                "Change it immediately."
>>>>>>> 190d231e31b36d3987a34c9ac1a71bfabbb71af7
            )


        # ========================================
        # GRADE
        # ========================================

        if score == 6:

            grade = "A+"

        elif score == 5:

            grade = "A"

        elif score == 4:

            grade = "B"

        elif score == 3:

            grade = "C"

        elif score == 2:

            grade = "D"

        else:

            grade = "F"


        # ========================================
        # SECURITY INDEX
        # ========================================

        security_index = {

            6: 100,
<<<<<<< HEAD

            5: 90,

            4: 75,

            3: 60,

            2: 40,

            1: 20,

=======
            5: 90,
            4: 75,
            3: 60,
            2: 40,
            1: 20,
>>>>>>> 190d231e31b36d3987a34c9ac1a71bfabbb71af7
            0: 0

        }.get(
            score,
            0
        )


        # ========================================
        # SAVE RESULT
        # ========================================

        save_result(
<<<<<<< HEAD

            score,

            strength,

            entropy,

            crack_time,

            breached,

            grade

=======
            score,
            strength,
            entropy,
            crack_time,
            breached,
            grade
>>>>>>> 190d231e31b36d3987a34c9ac1a71bfabbb71af7
        )


        # ========================================
<<<<<<< HEAD
        # RETURN SECURITY RESULTS
=======
        # RETURN RESULT
>>>>>>> 190d231e31b36d3987a34c9ac1a71bfabbb71af7
        # ========================================

        return jsonify({

            "score":
                security_index,

            "grade":
                grade,

            "strength":
                strength,

            "entropy":
                entropy,

            "crack_time":
                crack_time,

            "breach":
                breached,

            "breach_count":
                breach_count,

            "suggestions":
                suggestions

        })


    except Exception as e:

        print(
            "CHECK ERROR:",
            e
        )

        return jsonify({

            "error":
                "Unable to analyze password."

        }), 500


# ========================================
<<<<<<< HEAD
# AI SECURITY ADVISOR API
=======
# CURRENT AI REPORT API
# ========================================

@app.route(
    "/api/current-ai-report"
)
def current_ai_report():

    return jsonify({

        "ai_report":
            session.get(
                "ai_report"
            )

    })


# ========================================
# AI SECURITY ADVISOR API
#
# IMPORTANT:
# THIS ROUTE EXISTS ONLY ONCE
>>>>>>> 190d231e31b36d3987a34c9ac1a71bfabbb71af7
# ========================================

@app.route(
    "/api/ai-advisor",
    methods=["POST"]
)
def ai_advisor_api():

    print(
        "AI ADVISOR ROUTE CALLED"
    )

    try:

<<<<<<< HEAD
        data = request.get_json()


        # ========================================
        # VALIDATE REQUEST
        # ========================================
=======
        # ========================================
        # GET DATA FROM JAVASCRIPT
        # ========================================

        data = request.get_json()

        print(
            "AI DATA RECEIVED:",
            data
        )

>>>>>>> 190d231e31b36d3987a34c9ac1a71bfabbb71af7

        if not data:

            return jsonify({

                "success": False,

                "ai_report":
                    "No analysis data received."

            }), 400


        # ========================================
<<<<<<< HEAD
        # RECEIVE SECURITY ANALYSIS
        # ========================================
        #
        # IMPORTANT:
        # The actual password is NOT received here.
        #
        # Only security-analysis results
        # are sent to Gemini.
        #
=======
        # GET ANALYSIS VALUES
>>>>>>> 190d231e31b36d3987a34c9ac1a71bfabbb71af7
        # ========================================

        score = data.get(
            "score",
            0
        )

        strength = data.get(
            "strength",
            "Unknown"
        )

        entropy = data.get(
            "entropy",
            0
        )

        crack_time = data.get(
            "crack_time",
            "--"
        )

        breach = data.get(
            "breach",
            False
        )

        suggestions = data.get(
            "suggestions",
            []
        )


        # ========================================
<<<<<<< HEAD
        # PREPARE ANALYSIS
        # ========================================

        analysis = {
=======
        # GENERATE GEMINI REPORT
        # ========================================

        print(
            "Calling Gemini for AI Advisor..."
        )


        ai_report = generate_security_report({
>>>>>>> 190d231e31b36d3987a34c9ac1a71bfabbb71af7

            "score":
                score,

            "strength":
                strength,

            "entropy":
                entropy,

            "crack_time":
                crack_time,

            "breach":
                breach,

            "suggestions":
                suggestions

<<<<<<< HEAD
        }


        # ========================================
        # GENERATE AI REPORT
        # ========================================

        print(
            "Calling Gemini for "
            "AI Security Advisor..."
        )


        ai_report = \
            generate_security_report(
                analysis
            )


        print(
            "Gemini AI Security Advisor "
            "response received."
=======
        })


        print(
            "Gemini AI Advisor response received"
        )


        print(
            "AI REPORT:",
            ai_report
>>>>>>> 190d231e31b36d3987a34c9ac1a71bfabbb71af7
        )


        # ========================================
<<<<<<< HEAD
        # STORE REPORT IN SESSION
        # ========================================

        session[
            "ai_report"
        ] = ai_report
=======
        # SAVE NEW REPORT IN SESSION
        # ========================================

        session["ai_report"] = ai_report
>>>>>>> 190d231e31b36d3987a34c9ac1a71bfabbb71af7

        session.modified = True


<<<<<<< HEAD
        # ========================================
        # RETURN REPORT
=======
        print(
            "NEW AI REPORT SAVED TO SESSION"
        )


        # ========================================
        # SEND REPORT TO JAVASCRIPT
>>>>>>> 190d231e31b36d3987a34c9ac1a71bfabbb71af7
        # ========================================

        return jsonify({

            "success": True,

            "ai_report":
                ai_report

        })


    except Exception as e:

        print(
            "AI ADVISOR ERROR:",
            e
        )

<<<<<<< HEAD

=======
>>>>>>> 190d231e31b36d3987a34c9ac1a71bfabbb71af7
        return jsonify({

            "success": False,

            "ai_report":
<<<<<<< HEAD
                "AI Security Advisor is "
                "currently unavailable."

        }), 500

@app.route("/test-gemini")
def test_gemini():

    try:
        from google import genai
        import os

        client = genai.Client(
            api_key=os.getenv("GEMINI_API_KEY")
        )

        response = client.models.generate_content(
            model="gemini-3.1-flash-lite",
            contents="Reply only with: Kavach Pro Gemini is working"
        )

        return response.text

    except Exception as e:

        return f"Gemini Error: {e}", 500
    # ========================================
# SECURITY PULSE STATISTICS
# ========================================

@app.route("/api/security-stats")
def security_stats():

    try:

        return jsonify({
            "total": total_checks(),
            "strong": strong_passwords(),
            "breached": breached_passwords()
        })

    except Exception as e:

        print("SECURITY STATS ERROR:", e)

        return jsonify({
            "total": 0,
            "strong": 0,
            "breached": 0,
            "error": "Unable to load security statistics"
        }), 500
        
        
=======
                "AI Security Advisor is currently unavailable."

        }), 500


>>>>>>> 190d231e31b36d3987a34c9ac1a71bfabbb71af7
# ========================================
# RUN FLASK
# ========================================

if __name__ == "__main__":

    app.run(
        debug=True
    )