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

// Security Index circle
const securityCircle =
    document.querySelector(".circle");

const circleValue =
    document.querySelector(".circle span");


let isAnalyzing = false;


// ========================================
// SECURITY CIRCLE
// ========================================

function updateSecurityCircle(value) {

    if (!securityCircle) {
        return;
    }

    // Convert score into a safe percentage
    let percentage = Number(value) || 0;

    percentage = Math.max(
        0,
        Math.min(100, percentage)
    );


    // Calculate degrees
    const degrees =
        percentage * 3.6;


    // Dynamic circular progress
    securityCircle.style.background =
        `conic-gradient(
            #22c55e 0deg ${degrees}deg,
            #1e293b ${degrees}deg 360deg
        )`;


    // Update number inside circle
    if (circleValue) {

        circleValue.textContent =
            `${percentage}%`;

    }

}


// ========================================
// PASSWORD VISIBILITY
// ========================================

if (togglePassword) {

    togglePassword.addEventListener(
        "click",
        function () {

            if (passwordInput.type === "password") {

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
            "AI report cleared:",
            result
        );


        return true;

    } catch (error) {

        console.error(
            "CLEAR AI REPORT ERROR:",
            error
        );

        return false;

    }

}


// ========================================
// RESET CHECKER UI
// ========================================

function resetCheckerUI() {

    // Score
    if (score) {

        score.textContent =
            "0%";

    }


    // Strength
    if (strength) {

        strength.textContent =
            "Waiting...";

    }


    // Grade
    if (grade) {

        grade.textContent =
            "--";

    }


    // Entropy
    if (entropy) {

        entropy.textContent =
            "--";

    }


    // Crack time
    if (crack) {

        crack.textContent =
            "--";

    }


    // Breach
    if (breach) {

        breach.textContent =
            "--";

    }


    // Progress bar
    if (progressBar) {

        progressBar.style.width =
            "0%";

    }


    // Security circle
    updateSecurityCircle(0);


    // AI report
    if (aiVerdict) {

        aiVerdict.textContent =
            "Waiting for password analysis...";

    }


    // Suggestions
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


            if (password === "") {

                resetCheckerUI();

                await clearAIReport();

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

            if (event.key === "Enter") {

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


    // ========================================
    // ANALYZING BUTTON
    // ========================================

    if (checkBtn) {

        checkBtn.disabled = true;

        checkBtn.textContent =
            "🛡 Analyzing...";

    }


    try {

        // ========================================
        // CLEAR PREVIOUS AI REPORT
        // ========================================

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
                        password: password
                    })

                }
            );


        const data =
            await response.json();


        console.log(
            "✅ Password analysis:",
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
        // GENERATE AI SECURITY REPORT
        // ========================================

        await generateAIVerdict(data);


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
    // GET SCORE
    // ========================================

    let currentScore =
        Number(data.score) || 0;


    currentScore =
        Math.max(
            0,
            Math.min(100, currentScore)
        );


    // ========================================
    // SCORE
    // ========================================

    if (score) {

        score.textContent =
            `${currentScore}%`;

    }


    // ========================================
    // SECURITY CIRCLE
    // ========================================

    updateSecurityCircle(
        currentScore
    );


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
            `${currentScore}%`;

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
        // CALL FLASK AI API
        // ========================================

        console.log(
            "📡 Sending analysis to /api/ai-advisor"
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

                    // Password is NOT sent here.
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
            "📡 AI API status:",
            response.status
        );


        const result =
            await response.json();


        // ========================================
        // AI RESPONSE
        // ========================================

        console.log(
            "🤖 AI Advisor response:",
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

                /*
                 * AI report is displayed as
                 * plain text for safety.
                 */

                aiVerdict.textContent =
                    result.ai_report;

            }


        } else {

            console.error(
                "❌ AI report was not generated."
            );


            if (aiVerdict) {

                aiVerdict.textContent =
                    result.ai_report ||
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

        if (
            passwordInput &&
            passwordInput.value.trim() === ""
        ) {

            resetCheckerUI();

        }

    }
);
// ========================================
// LOAD SECURITY PULSE STATISTICS
// ========================================

async function loadSecurityPulse() {

    try {

        const response = await fetch(
            "/api/security-stats",
            {
                cache: "no-store"
            }
        );

        if (!response.ok) {
            throw new Error("Failed to load statistics");
        }

        const data = await response.json();

        const tested =
            document.getElementById("pulse-tested");

        const strong =
            document.getElementById("pulse-strong");

        const breached =
            document.getElementById("pulse-breached");


        if (tested) {
            tested.textContent =
                data.total || 0;
        }

        if (strong) {
            strong.textContent =
                data.strong || 0;
        }

        if (breached) {
            breached.textContent =
                data.breached || 0;
        }


        console.log(
            "Security Pulse:",
            data
        );

    } catch (error) {

        console.error(
            "Security Pulse Error:",
            error
        );

    }

}


// ========================================
// START SECURITY PULSE
// ========================================

document.addEventListener(
    "DOMContentLoaded",
    loadSecurityPulse
);
// ========================================
// KAVACH SECURITY PULSE
// LIVE DATABASE STATISTICS
// ========================================

async function loadSecurityPulse() {

    try {

        const response = await fetch(
            "/api/security-stats",
            {
                method: "GET",
                cache: "no-store"
            }
        );

        if (!response.ok) {
            throw new Error("Security statistics request failed");
        }

        const data = await response.json();

        console.log("🔐 Security Pulse:", data);


        // ------------------------------------
        // GET ELEMENTS
        // ------------------------------------

        const tested =
            document.getElementById("pulse-tested");

        const strong =
            document.getElementById("pulse-strong");

        const breached =
            document.getElementById("pulse-breached");


        // ------------------------------------
        // UPDATE NUMBERS
        // ------------------------------------

        if (tested) {
            tested.textContent = data.total || 0;
        }

        if (strong) {
            strong.textContent = data.strong || 0;
        }

        if (breached) {
            breached.textContent = data.breached || 0;
        }


    } catch (error) {

        console.error(
            "❌ Security Pulse Error:",
            error
        );

    }

}


// ========================================
// LOAD WHEN PAGE OPENS
// ========================================

document.addEventListener(
    "DOMContentLoaded",
    function () {

        loadSecurityPulse();

    }
);