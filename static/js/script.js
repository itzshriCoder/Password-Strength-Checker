// ========================================
// KAVACH PRO
// PASSWORD CHECKER
// script.js
// ========================================


// ========================================
// ELEMENTS
// ========================================

const passwordInput =
    document.getElementById("password");

const checkBtn =
    document.getElementById("checkBtn");

const togglePassword =
    document.getElementById("togglePassword");

const progressBar =
    document.querySelector(".progress-bar");

const score =
    document.getElementById("score");

const strength =
    document.getElementById("strength");

const grade =
    document.getElementById("grade");

const entropy =
    document.getElementById("entropy");

const crack =
    document.getElementById("crack");

const breach =
    document.getElementById("breach");

const aiVerdict =
    document.getElementById("aiVerdict");

const tips =
    document.getElementById("tips");

let isAnalyzing = false;


// ========================================
// PASSWORD VISIBILITY
// ========================================

if (togglePassword) {

    togglePassword.addEventListener(
        "click",
        function () {

            if (
                passwordInput.type === "password"
            ) {

                passwordInput.type = "text";

                togglePassword.textContent =
                    "🙈";

            } else {

                passwordInput.type =
                    "password";

                togglePassword.textContent =
                    "👁";

            }

        }
    );

}


// ========================================
// CLEAR AI REPORT
// ========================================

async function clearAIReport() {

    try {

        console.log(
            "🧹 Clearing previous AI report..."
        );

        const response =
            await fetch(
                "/api/clear-ai-report",
                {
                    method: "POST",

                    cache: "no-store",

                    headers: {
                        "Content-Type":
                            "application/json"
                    }
                }
            );


        if (!response.ok) {

            throw new Error(
                "Unable to clear AI report."
            );

        }


        const result =
            await response.json();


        console.log(
            "✅ AI report cleared:",
            result
        );


        return true;


    } catch (error) {

        console.error(
            "❌ CLEAR AI REPORT ERROR:",
            error
        );

        return false;

    }

}


// ========================================
// RESET CHECKER UI
// ========================================

function resetCheckerUI() {

    if (score) {

        score.textContent =
            "0%";

    }


    if (strength) {

        strength.textContent =
            "Waiting...";

    }


    if (grade) {

        grade.textContent =
            "--";

    }


    if (entropy) {

        entropy.textContent =
            "--";

    }


    if (crack) {

        crack.textContent =
            "--";

    }


    if (breach) {

        breach.textContent =
            "--";

    }


    if (progressBar) {

        progressBar.style.width =
            "0%";

    }


    if (aiVerdict) {

        aiVerdict.textContent =
            "Waiting for password analysis...";

    }


    if (tips) {

        tips.innerHTML =
            "<li>Enter a password to begin analysis.</li>";

    }

}


// ========================================
// PASSWORD INPUT
// ========================================

if (passwordInput) {

    passwordInput.addEventListener(
        "input",
        async function () {

            const password =
                passwordInput.value.trim();


            // ========================================
            // PASSWORD CLEARED
            // ========================================

            if (password === "") {

                resetCheckerUI();

                await clearAIReport();

                return;

            }

        }
    );

}


// ========================================
// CHECK BUTTON
// ========================================

if (checkBtn) {

    checkBtn.addEventListener(
        "click",
        checkPassword
    );

}


// ========================================
// ENTER KEY
// ========================================

if (passwordInput) {

    passwordInput.addEventListener(
        "keydown",
        function (event) {

            if (
                event.key === "Enter"
            ) {

                event.preventDefault();

                checkPassword();

            }

        }
    );

}


// ========================================
// PASSWORD CHECK
// ========================================

async function checkPassword() {

    if (isAnalyzing) {

        return;

    }


    if (!passwordInput) {

        console.error(
            "Password input not found."
        );

        return;

    }


    const password =
        passwordInput.value.trim();


    // ========================================
    // EMPTY PASSWORD
    // ========================================

    if (password === "") {

        resetCheckerUI();

        await clearAIReport();

        alert(
            "Please enter a password."
        );

        return;

    }


    isAnalyzing = true;


    if (checkBtn) {

        checkBtn.disabled = true;

        checkBtn.textContent =
            "🛡 Analyzing...";

    }


    try {

        // ========================================
        // CLEAR OLD AI REPORT
        // ========================================

        console.log(
            "🧹 Clearing previous AI report..."
        );

        await clearAIReport();


        // ========================================
        // PASSWORD ANALYSIS
        // ========================================

        console.log(
            "🔐 Sending password to /check..."
        );


        const response =
            await fetch(
                "/check",
                {
                    method: "POST",

                    cache: "no-store",

                    headers: {
                        "Content-Type":
                            "application/json"
                    },

                    body: JSON.stringify({

                        password:
                            password

                    })

                }
            );


        const data =
            await response.json();


        console.log(
            "✅ CHECK RESPONSE:",
            data
        );


        if (!response.ok) {

            throw new Error(
                data.error ||
                "Password analysis failed."
            );

        }


        if (data.error) {

            throw new Error(
                data.error
            );

        }


        // ========================================
        // UPDATE CHECKER UI
        // ========================================

        updateUI(data);


        // ========================================
        // GENERATE AI REPORT
        // ========================================

        console.log(
            "🤖 NOW CALLING AI ADVISOR..."
        );


        await generateAIVerdict(data);


        console.log(
            "✅ AI ADVISOR COMPLETED"
        );


    } catch (error) {

        console.error(
            "❌ CHECK ERROR:",
            error
        );


        if (aiVerdict) {

            aiVerdict.textContent =
                "Unable to complete security analysis.";

        }

    } finally {

        isAnalyzing = false;


        if (checkBtn) {

            checkBtn.disabled = false;

            checkBtn.textContent =
                "🛡 Analyze Password";

        }

    }

}


// ========================================
// UPDATE CHECKER UI
// ========================================

function updateUI(data) {

    // ========================================
    // SCORE
    // ========================================

    if (score) {

        score.textContent =
            `${data.score || 0}%`;

    }


    // ========================================
    // STRENGTH
    // ========================================

    if (strength) {

        strength.textContent =
            data.strength || "Unknown";

    }


    // ========================================
    // GRADE
    // ========================================

    if (grade) {

        grade.textContent =
            data.grade || "--";

    }


    // ========================================
    // ENTROPY
    // ========================================

    if (entropy) {

        entropy.textContent =
            data.entropy !== undefined
                ? `${data.entropy} bits`
                : "--";

    }


    // ========================================
    // CRACK TIME
    // ========================================

    if (crack) {

        crack.textContent =
            data.crack_time || "--";

    }


    // ========================================
    // BREACH
    // ========================================

    if (breach) {

        if (data.breach) {

            breach.textContent =
                `⚠ Breached (${data.breach_count || 0})`;

        } else {

            breach.textContent =
                "✓ Not Found";

        }

    }


    // ========================================
    // PROGRESS BAR
    // ========================================

    if (progressBar) {

        progressBar.style.width =
            `${data.score || 0}%`;

    }


    // ========================================
    // SUGGESTIONS
    // ========================================

    if (tips) {

        tips.innerHTML = "";


        if (
            data.suggestions &&
            data.suggestions.length > 0
        ) {

            data.suggestions.forEach(
                function (suggestion) {

                    const li =
                        document.createElement(
                            "li"
                        );

                    li.textContent =
                        suggestion;

                    tips.appendChild(li);

                }
            );

        } else {

            const li =
                document.createElement(
                    "li"
                );

            li.textContent =
                "Your password meets the current security checks.";

            tips.appendChild(li);

        }

    }

}


// ========================================
// GENERATE AI SECURITY REPORT
// ========================================

async function generateAIVerdict(data) {

    console.log(
        "🤖 Starting AI Advisor..."
    );


    try {

        // ========================================
        // SHOW LOADING
        // ========================================

        if (aiVerdict) {

            aiVerdict.textContent =
                "🤖 Generating AI security verdict...";

        }


        // ========================================
        // SEND DATA TO FLASK
        // ========================================

        console.log(
            "📡 Sending analysis to /api/ai-advisor..."
        );


        const response =
            await fetch(
                "/api/ai-advisor",
                {
                    method: "POST",

                    cache: "no-store",

                    headers: {
                        "Content-Type":
                            "application/json"
                    },

                    body: JSON.stringify({

                        score:
                            data.score,

                        strength:
                            data.strength,

                        entropy:
                            data.entropy,

                        crack_time:
                            data.crack_time,

                        breach:
                            data.breach,

                        suggestions:
                            data.suggestions || []

                    })

                }
            );


        // ========================================
        // API STATUS
        // ========================================

        console.log(
            "📡 AI API STATUS:",
            response.status
        );


        const result =
            await response.json();


        // ========================================
        // AI RESPONSE
        // ========================================

        console.log(
            "🤖 AI RESPONSE:",
            result
        );


        // ========================================
        // SUCCESS
        // ========================================

        if (
            response.ok &&
            result.success &&
            result.ai_report
        ) {

            console.log(
                "✅ NEW AI REPORT GENERATED"
            );


            if (aiVerdict) {

                aiVerdict.innerHTML =
                    result.ai_report
                        .replace(
                            /\n/g,
                            "<br>"
                        );

            }

        } else {

            console.error(
                "❌ AI REPORT NOT GENERATED"
            );


            if (aiVerdict) {

                aiVerdict.textContent =
                    "AI Security Advisor is currently unavailable.";

            }

        }


    } catch (error) {

        console.error(
            "❌ AI ADVISOR ERROR:",
            error
        );


        if (aiVerdict) {

            aiVerdict.textContent =
                "AI Security Advisor is currently unavailable.";

        }

    }

}


// ========================================
// INITIAL STATE
// ========================================

document.addEventListener(
    "DOMContentLoaded",
    function () {

        console.log(
            "🚀 Kavach Pro script loaded."
        );


        if (
            passwordInput &&
            passwordInput.value.trim() === ""
        ) {

            resetCheckerUI();

        }

    }
);