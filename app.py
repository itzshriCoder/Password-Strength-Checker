# ========================================
# KAVACH PRO
# app.py
# ========================================

import re

from flask import Flask, render_template, request, jsonify, session, make_response

from database import (
    create_table,
    save_result,
    total_checks,
    strong_passwords,
    medium_passwords,
    weak_passwords,
    breached_passwords,
    average_entropy,
)

from strength_checker import check_password_strength
from entropy import calculate_entropy
from crack_time import estimate_crack_time
from breach_checker import check_breach


app = Flask(__name__)
app.secret_key = "kavach-pro-session-key"

# Create the SQLite table when the application starts.
create_table()


# ========================================
# PAGE ROUTES
# ========================================

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/checker")
def checker():
    return render_template("checker.html")


@app.route("/dashboard")
def dashboard():
    total = total_checks()
    strong = strong_passwords()
    medium = medium_passwords()
    weak = weak_passwords()
    breached = breached_passwords()
    entropy = average_entropy()

    return render_template(
        "dashboard.html",
        total=total,
        strong=strong,
        medium=medium,
        weak=weak,
        breached=breached,
        entropy=entropy,
    )


@app.route("/grade-info")
def grade_info():
    return render_template("grade_info.html")


@app.route("/entropy-info")
def entropy_info():
    return render_template("entropy_info.html")


@app.route("/cracktime-info")
def cracktime_info():
    return render_template("cracktime_info.html")


@app.route("/breach-info")
def breach_info():
    return render_template("breach_info.html")


@app.route("/ai-advisor")
def ai_advisor():
    ai_report = session.get("ai_report")

    response = make_response(
        render_template(
            "ai_advisor.html",
            ai_report=ai_report
        )
    )

    response.headers["Cache-Control"] = (
        "no-store, no-cache, must-revalidate, max-age=0"
    )
    response.headers["Pragma"] = "no-cache"
    response.headers["Expires"] = "0"

    return response


# ========================================
# STATISTICS API
# ========================================

def get_statistics():
    return {
        "total": total_checks(),
        "strong": strong_passwords(),
        "medium": medium_passwords(),
        "weak": weak_passwords(),
        "breached": breached_passwords(),
        "entropy": average_entropy(),
    }


@app.route("/api/stats")
@app.route("/api/security-stats")
def api_stats():
    return jsonify(get_statistics())


# ========================================
# PASSWORD CHECK API
# ========================================

@app.route("/check", methods=["POST"])
def check():

    data = request.get_json(silent=True) or {}
    password = str(data.get("password", ""))

    if not password:
        return jsonify({
            "score": 0,
            "raw_score": 0,
            "grade": "--",
            "strength": "Empty Password",
            "entropy": 0,
            "crack_time": "--",
            "breached": False,
            "breach": False,
            "breach_count": 0,
            "suggestions": [
                "Please enter a password."
            ],
        })

    try:

        # ----------------------------------------
        # PASSWORD STRENGTH
        # ----------------------------------------

        raw_score, strength, suggestions = (
            check_password_strength(password)
        )

        # ----------------------------------------
        # ENTROPY
        # ----------------------------------------

        entropy = calculate_entropy(password)

        # ----------------------------------------
        # CRACK TIME
        # ----------------------------------------

        crack_time = estimate_crack_time(entropy)

        # ----------------------------------------
        # BREACH CHECK
        # ----------------------------------------

        breached, breach_count = check_breach(password)

        if breached:
            suggestions = list(suggestions)

            suggestions.insert(
                0,
                "This password has appeared in a known data breach. "
                "Change it immediately.",
            )

        # ----------------------------------------
        # SECURITY INDEX
        # ----------------------------------------

        security_index = {
            0: 0,
            1: 20,
            2: 40,
            3: 60,
            4: 75,
            5: 90,
            6: 100,
        }.get(int(raw_score), 0)

        # ----------------------------------------
        # SECURITY GRADE
        # ----------------------------------------

        grade = {
            6: "A+",
            5: "A",
            4: "B",
            3: "C",
            2: "D",
            1: "F",
            0: "F",
        }.get(int(raw_score), "F")

        # ----------------------------------------
        # SAVE RESULT TO SQLITE
        # ----------------------------------------

        save_result(
            score=int(raw_score),
            strength=strength,
            entropy=entropy,
            crack_time=crack_time,
            breached=breached,
            grade=grade,
        )

        # ----------------------------------------
        # RESPONSE
        # ----------------------------------------

        return jsonify({
            "score": security_index,
            "raw_score": int(raw_score),
            "grade": grade,
            "strength": strength,
            "entropy": entropy,
            "crack_time": crack_time,
            "breached": bool(breached),
            "breach": bool(breached),
            "breach_count": int(breach_count),
            "suggestions": suggestions,
        })

    except Exception as error:

        app.logger.exception(
            "Password analysis failed"
        )

        return jsonify({
            "error": str(error)
        }), 500


# ========================================
# AI SECURITY ADVISOR API
# ========================================

@app.route("/api/clear-ai-report", methods=["POST"])
def clear_ai_report():

    session.pop("ai_report", None)
    session.modified = True

    return jsonify({
        "success": True,
        "message": "Previous AI report cleared.",
    })


@app.route("/api/ai-advisor", methods=["POST"])
def api_ai_advisor():

    data = request.get_json(silent=True) or {}

    # Never accept or send the actual password
    # to the AI service.
    analysis = {
        "score": data.get("score", 0),
        "strength": data.get(
            "strength",
            "Unknown"
        ),
        "entropy": data.get(
            "entropy",
            0
        ),
        "crack_time": data.get(
            "crack_time",
            "--"
        ),
        "breach": data.get(
            "breach",
            data.get(
                "breached",
                False
            )
        ),
        "suggestions": data.get(
            "suggestions",
            []
        ),
    }

    try:

        from ai_advisor import (
            generate_security_report
        )

        report = generate_security_report(
            analysis
        )

        # Remove HTML tags before sending
        # plain text to the checker.
        plain_report = re.sub(
            r"<[^>]+>",
            " ",
            str(report)
        )

        plain_report = re.sub(
            r"\s+",
            " ",
            plain_report
        ).strip()

        if not plain_report:
            raise RuntimeError(
                "AI Security Advisor returned "
                "an empty report."
            )

        session["ai_report"] = str(report)
        session.modified = True

        return jsonify({
            "success": True,
            "ai_report": plain_report,
        })

    except Exception as error:

        app.logger.warning(
            "AI Advisor unavailable: %s",
            error
        )

        return jsonify({
            "success": False,
            "ai_report": (
                "AI Security Advisor is currently "
                "unavailable. You can still use "
                "the password analysis and dashboard."
            ),
        }), 200


# ========================================
# RUN APPLICATION
# ========================================

if __name__ == "__main__":
    app.run(debug=True)