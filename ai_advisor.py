<<<<<<< HEAD
# ========================================
# KAVACH PRO
# AI SECURITY ADVISOR
# ai_advisor.py
# ========================================

import os
import html
import re

from dotenv import load_dotenv
from google import genai
from markupsafe import Markup


# ========================================
# LOAD ENVIRONMENT VARIABLES
# ========================================

load_dotenv()


# ========================================
# GEMINI CONFIGURATION
# ========================================

GEMINI_API_KEY = os.getenv(
    "GEMINI_API_KEY"
)


if not GEMINI_API_KEY:

    raise ValueError(
        "GEMINI_API_KEY not found in .env file."
    )


client = genai.Client(
    api_key=GEMINI_API_KEY
)


# ========================================
# GENERATE SECURITY REPORT
# ========================================

def generate_security_report(
    analysis
):

    """
    Generate a structured AI-powered
    password security report.

    IMPORTANT:
    The actual password is NEVER sent
    to Gemini.

    Only security analysis results
    are provided.
    """


    # ====================================
    # EXTRACT ANALYSIS DATA
    # ====================================

    score = analysis.get(
        "score",
        0
    )

    strength = analysis.get(
        "strength",
        "Unknown"
    )

    entropy = analysis.get(
        "entropy",
        0
    )

    crack_time = analysis.get(
        "crack_time",
        "--"
    )

    breach = analysis.get(
        "breach",
        False
    )

    suggestions = analysis.get(
        "suggestions",
        []
    )


    # ====================================
    # PREPARE SUGGESTIONS
    # ====================================

    if isinstance(
        suggestions,
        list
    ):

        suggestions_text = "\n".join(
            f"- {item}"
            for item in suggestions
        )

    else:

        suggestions_text = str(
            suggestions
        )


    # ====================================
    # BREACH STATUS
    # ====================================

    if breach:

        breach_status = (
            "Password Found in Data Breach"
        )

    else:

        breach_status = (
            "No Known Data Breach Detected"
        )


    # ====================================
    # GEMINI PROMPT
    # ====================================

    prompt = f"""
You are the AI Security Advisor
for Kavach Pro, a password security
application.

Analyze ONLY the following security
analysis results.

Security Score: {score}/100
Strength: {strength}
Entropy: {entropy} bits
Estimated Crack Time: {crack_time}
Breach Status: {breach_status}

Existing Recommendations:
{suggestions_text}


Create a concise professional report.

Return the report using EXACTLY these
section headings:

OVERALL ASSESSMENT

SECURITY SCORE ANALYSIS

MAIN SECURITY RISKS

PRACTICAL RECOMMENDATIONS


Rules:

- Do NOT generate HTML.
- Do NOT use Markdown.
- Do NOT use <div>, <h1>, <h2>, <h3>,
  <p>, <span> or any HTML tags.
- Do NOT use ** or ###.
- Do NOT reveal the password.
- The actual password was never provided.
- Do not invent security values.
- Use only the supplied information.
- Keep the report around 100-130 words.
- Give 2 or 3 risks.
- Give 3 practical recommendations.
- Keep the language simple and professional.

Return ONLY the report.
"""


    # ====================================
    # CALL GEMINI
    # ====================================

    try:

        response = client.models.generate_content(

            model="gemini-3.1-flash-lite",

            contents=prompt

        )


        # ====================================
        # VALIDATE RESPONSE
        # ====================================

        if not response:

            return Markup(
                """
                <div class="ai-error">
                    AI Security Advisor did not
                    return a response.
                </div>
                """
            )


        if not response.text:

            return Markup(
                """
                <div class="ai-error">
                    AI Security Advisor returned
                    an empty report.
                </div>
                """
            )


        report = response.text.strip()


        # ====================================
        # CLEAN GEMINI RESPONSE
        # ====================================

        # Remove accidental code fences

        report = re.sub(
            r"```(?:text|markdown)?",
            "",
            report,
            flags=re.IGNORECASE
        )

        report = report.replace(
            "```",
            ""
        )

        report = report.strip()


        # ====================================
        # EXTRACT SECTIONS
        # ====================================

        overall = extract_section(
            report,
            "OVERALL ASSESSMENT",
            "SECURITY SCORE ANALYSIS"
        )


        score_analysis = extract_section(
            report,
            "SECURITY SCORE ANALYSIS",
            "MAIN SECURITY RISKS"
        )


        risks = extract_section(
            report,
            "MAIN SECURITY RISKS",
            "PRACTICAL RECOMMENDATIONS"
        )


        recommendations = extract_section(
            report,
            "PRACTICAL RECOMMENDATIONS",
            None
        )


        # ====================================
        # CLEAN SECTIONS
        # ====================================

        overall = clean_text(
            overall
        )

        score_analysis = clean_text(
            score_analysis
        )

        risks = clean_text(
            risks
        )

        recommendations = clean_text(
            recommendations
        )


        # ====================================
        # BUILD RISK LIST
        # ====================================

        risk_items = parse_list(
            risks
        )


        # ====================================
        # BUILD RECOMMENDATION LIST
        # ====================================

        recommendation_items = parse_list(
            recommendations
        )


        # ====================================
        # FALLBACK
        # ====================================

        if not risk_items:

            risk_items = [
                "No major risks identified by the AI advisor."
            ]


        if not recommendation_items:

            if isinstance(
                suggestions,
                list
            ) and suggestions:

                recommendation_items = [
                    str(item)
                    for item in suggestions[:3]
                ]

            else:

                recommendation_items = [
                    "Use a unique password for this account.",
                    "Avoid reusing passwords across different services.",
                    "Enable multi-factor authentication where available."
                ]


        # ====================================
        # ESCAPE TEXT
        # ====================================

        overall_html = html.escape(
            overall
        )

        score_analysis_html = html.escape(
            score_analysis
        )

        strength_html = html.escape(
            str(strength)
        )

        entropy_html = html.escape(
            str(entropy)
        )

        crack_time_html = html.escape(
            str(crack_time)
        )

        breach_html = html.escape(
            breach_status
        )


        # ====================================
        # RISK HTML
        # ====================================

        risks_html = ""

        for item in risk_items:

            risks_html += f"""
                <li>
                    {html.escape(str(item))}
                </li>
            """


        # ====================================
        # RECOMMENDATION HTML
        # ====================================

        recommendations_html = ""

        for item in recommendation_items:

            recommendations_html += f"""
                <li>
                    {html.escape(str(item))}
                </li>
            """


        # ====================================
        # STATUS
        # ====================================

        if breach:

            status_class = "danger"

            status_icon = (
                "fa-solid fa-triangle-exclamation"
            )

            status_text = (
                "Password Found in Data Breach"
            )

        else:

            status_class = "safe"

            status_icon = (
                "fa-solid fa-circle-check"
            )

            status_text = (
                "No Known Data Breach Detected"
            )


        # ====================================
        # FINAL STRUCTURED REPORT
        # ====================================

        report_html = f"""

        <div class="ai-report">


            <!-- =================================
                 STATUS
            ================================== -->

            <div class="ai-status {status_class}">

                <i class="{status_icon}"></i>

                <span>
                    {html.escape(status_text)}
                </span>

            </div>


            <!-- =================================
                 OVERALL ASSESSMENT
            ================================== -->

            <div class="ai-section">

                <div class="ai-section-title">

                    <i class="fa-solid fa-shield-halved"></i>

                    <h3>
                        Overall Security Assessment
                    </h3>

                </div>

                <p>
                    {overall_html}
                </p>

            </div>


            <!-- =================================
                 SCORE ANALYSIS
            ================================== -->

            <div class="ai-section">

                <div class="ai-section-title">

                    <i class="fa-solid fa-chart-line"></i>

                    <h3>
                        Security Score Analysis
                    </h3>

                </div>


                <div class="ai-score">

                    <span class="score-number">
                        {html.escape(str(score))}
                    </span>

                    <span class="score-label">
                        / 100
                    </span>

                </div>


                <p>
                    {score_analysis_html}
                </p>

            </div>


            <!-- =================================
                 SECURITY DETAILS
            ================================== -->

            <div class="ai-section">

                <div class="ai-section-title">

                    <i class="fa-solid fa-lock"></i>

                    <h3>
                        Security Details
                    </h3>

                </div>


                <div class="ai-details">


                    <div class="detail-box">

                        <span>
                            Strength
                        </span>

                        <strong>
                            {strength_html}
                        </strong>

                    </div>


                    <div class="detail-box">

                        <span>
                            Entropy
                        </span>

                        <strong>
                            {entropy_html} bits
                        </strong>

                    </div>


                    <div class="detail-box">

                        <span>
                            Crack Time
                        </span>

                        <strong>
                            {crack_time_html}
                        </strong>

                    </div>


                    <div class="detail-box">

                        <span>
                            Breach Status
                        </span>

                        <strong>
                            {breach_html}
                        </strong>

                    </div>


                </div>

            </div>


            <!-- =================================
                 MAIN RISKS
            ================================== -->

            <div class="ai-section risk-section">

                <div class="ai-section-title">

                    <i class="fa-solid fa-triangle-exclamation"></i>

                    <h3>
                        Main Security Risks
                    </h3>

                </div>


                <ul class="ai-list">

                    {risks_html}

                </ul>

            </div>


            <!-- =================================
                 RECOMMENDATIONS
            ================================== -->

            <div class="ai-section recommendation-section">

                <div class="ai-section-title">

                    <i class="fa-solid fa-lightbulb"></i>

                    <h3>
                        Practical Recommendations
                    </h3>

                </div>


                <ol class="ai-list">

                    {recommendations_html}

                </ol>

            </div>


        </div>

        """


        # ====================================
        # RETURN SAFE HTML
        # ====================================

        return Markup(
            report_html
        )


    # ====================================
    # ERROR HANDLING
    # ====================================

    except Exception as error:

        print(
            "AI SECURITY ADVISOR ERROR:",
            error
        )


        return Markup(
            """
            <div class="ai-error">

                <i class="fa-solid fa-triangle-exclamation"></i>

                AI Security Advisor is currently
                unavailable. Please try again later.

            </div>
            """
        )


# ========================================
# EXTRACT SECTION
# ========================================

def extract_section(
    text,
    start_heading,
    end_heading
):

    start_pattern = re.escape(
        start_heading
    )

    if end_heading:

        end_pattern = re.escape(
            end_heading
        )

        pattern = (
            start_pattern
            + r"\s*:?\s*"
            + r"(.*?)"
            + r"(?="
            + end_pattern
            + r"\s*:?)"
        )

    else:

        pattern = (
            start_pattern
            + r"\s*:?\s*"
            + r"(.*)"
        )


    match = re.search(
        pattern,
        text,
        flags=re.IGNORECASE | re.DOTALL
    )


    if match:

        return match.group(1).strip()


    return ""


# ========================================
# CLEAN TEXT
# ========================================

def clean_text(text):

    text = text.strip()

    text = re.sub(
        r"^[:\-]+",
        "",
        text
    )

    text = re.sub(
        r"\*\*",
        "",
        text
    )

    return text.strip()


# ========================================
# PARSE BULLET / NUMBERED LIST
# ========================================

def parse_list(text):

    if not text:

        return []


    lines = text.splitlines()

    items = []


    for line in lines:

        line = line.strip()


        if not line:

            continue


        # Remove bullets

        line = re.sub(
            r"^[\-\*\•]\s*",
            "",
            line
        )


        # Remove numbering

        line = re.sub(
            r"^\d+[\.\)]\s*",
            "",
            line
        )


        line = line.strip()


        if line:

            items.append(
                line
            )


    return items
=======
import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError("GEMINI_API_KEY not found in .env file")

client = genai.Client(api_key=API_KEY)


def generate_security_report(result):

    print("Inside generate_security_report()")

    prompt = f"""
You are an AI cybersecurity advisor for a password security application
called Kavach Pro.

Analyze the following password security result:

Security Score: {result.get("score")}
Strength: {result.get("strength")}
Entropy: {result.get("entropy")} bits
Estimated Crack Time: {result.get("crack_time")}
Breach Status: {result.get("breach")}
Recommendations: {result.get("suggestions")}

Write a short and useful security report.

Include:
1. Overall security assessment
2. Why the password received this score
3. Main security risks
4. Practical recommendations

Keep the response between 80 and 120 words.

Do NOT reveal, repeat, or guess the actual password.
"""

    try:

        response = client.models.generate_content(
            model="gemini-3.1-flash-lite",
            contents=prompt
        )

        print("Gemini response received")

        if response.text:
            return response.text.strip()

        return "Gemini returned an empty security report."

    except Exception as e:

        print("Gemini Error:", e)

        return "AI Security Advisor is currently unavailable."
>>>>>>> 190d231e31b36d3987a34c9ac1a71bfabbb71af7
