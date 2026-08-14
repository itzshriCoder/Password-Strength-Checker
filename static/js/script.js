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

<<<<<<< HEAD
// Security Index circle
const securityCircle =
    document.querySelector(".circle");

const circleValue =
    document.querySelector(".circle span");


=======
>>>>>>> 190d231e31b36d3987a34c9ac1a71bfabbb71af7
let isAnalyzing = false;


// ========================================
<<<<<<< HEAD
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
=======
>>>>>>> 190d231e31b36d3987a34c9ac1a71bfabbb71af7
// PASSWORD VISIBILITY
// ========================================

if (togglePassword) {

    togglePassword.addEventListener(
        "click",
        function () {

<<<<<<< HEAD
            if (passwordInput.type === "password") {
=======
            if (
                passwordInput.type === "password"
            ) {
>>>>>>> 190d231e31b36d3987a34c9ac1a71bfabbb71af7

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

<<<<<<< HEAD
=======
        console.log(
            "🧹 Clearing previous AI report..."
        );

>>>>>>> 190d231e31b36d3987a34c9ac1a71bfabbb71af7
        const response =
            await fetch(
                "/api/clear-ai-report",
                {
                    method: "POST",
<<<<<<< HEAD
                    cache: "no-store",
=======

                    cache: "no-store",

>>>>>>> 190d231e31b36d3987a34c9ac1a71bfabbb71af7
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
<<<<<<< HEAD
            "AI report cleared:",
=======
            "✅ AI report cleared:",
>>>>>>> 190d231e31b36d3987a34c9ac1a71bfabbb71af7
            result
        );


        return true;

<<<<<<< HEAD
    } catch (error) {

        console.error(
            "CLEAR AI REPORT ERROR:",
=======

    } catch (error) {

        console.error(
            "❌ CLEAR AI REPORT ERROR:",
>>>>>>> 190d231e31b36d3987a34c9ac1a71bfabbb71af7
            error
        );

        return false;

    }

}


// ========================================
// RESET CHECKER UI
// ========================================

function resetCheckerUI() {

<<<<<<< HEAD
    // Score
=======
>>>>>>> 190d231e31b36d3987a34c9ac1a71bfabbb71af7
    if (score) {

        score.textContent =
            "0%";

    }


<<<<<<< HEAD
    // Strength
=======
>>>>>>> 190d231e31b36d3987a34c9ac1a71bfabbb71af7
    if (strength) {

        strength.textContent =
            "Waiting...";

    }


<<<<<<< HEAD
    // Grade
=======
>>>>>>> 190d231e31b36d3987a34c9ac1a71bfabbb71af7
    if (grade) {

        grade.textContent =
            "--";

    }


<<<<<<< HEAD
    // Entropy
=======
>>>>>>> 190d231e31b36d3987a34c9ac1a71bfabbb71af7
    if (entropy) {

        entropy.textContent =
            "--";

    }


<<<<<<< HEAD
    // Crack time
=======
>>>>>>> 190d231e31b36d3987a34c9ac1a71bfabbb71af7
    if (crack) {

        crack.textContent =
            "--";

    }


<<<<<<< HEAD
    // Breach
=======
>>>>>>> 190d231e31b36d3987a34c9ac1a71bfabbb71af7
    if (breach) {

        breach.textContent =
            "--";

    }


<<<<<<< HEAD
    // Progress bar
=======
>>>>>>> 190d231e31b36d3987a34c9ac1a71bfabbb71af7
    if (progressBar) {

        progressBar.style.width =
            "0%";

    }


<<<<<<< HEAD
    // Security circle
    updateSecurityCircle(0);


    // AI report
=======
>>>>>>> 190d231e31b36d3987a34c9ac1a71bfabbb71af7
    if (aiVerdict) {

        aiVerdict.textContent =
            "Waiting for password analysis...";

    }


<<<<<<< HEAD
    // Suggestions
=======
>>>>>>> 190d231e31b36d3987a34c9ac1a71bfabbb71af7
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


<<<<<<< HEAD
=======
            // ========================================
            // PASSWORD CLEARED
            // ========================================

>>>>>>> 190d231e31b36d3987a34c9ac1a71bfabbb71af7
            if (password === "") {

                resetCheckerUI();

                await clearAIReport();

<<<<<<< HEAD
=======
                return;

>>>>>>> 190d231e31b36d3987a34c9ac1a71bfabbb71af7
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

<<<<<<< HEAD
            if (event.key === "Enter") {
=======
            if (
                event.key === "Enter"
            ) {
>>>>>>> 190d231e31b36d3987a34c9ac1a71bfabbb71af7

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


<<<<<<< HEAD
=======
    if (!passwordInput) {

        console.error(
            "Password input not found."
        );

        return;

    }


>>>>>>> 190d231e31b36d3987a34c9ac1a71bfabbb71af7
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


<<<<<<< HEAD
    // ========================================
    // ANALYZING BUTTON
    // ========================================

=======
>>>>>>> 190d231e31b36d3987a34c9ac1a71bfabbb71af7
    if (checkBtn) {

        checkBtn.disabled = true;

        checkBtn.textContent =
            "🛡 Analyzing...";

    }


    try {

        // ========================================
<<<<<<< HEAD
        // CLEAR PREVIOUS AI REPORT
        // ========================================

=======
        // CLEAR OLD AI REPORT
        // ========================================

        console.log(
            "🧹 Clearing previous AI report..."
        );

>>>>>>> 190d231e31b36d3987a34c9ac1a71bfabbb71af7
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
<<<<<<< HEAD
                    cache: "no-store",
=======

                    cache: "no-store",

>>>>>>> 190d231e31b36d3987a34c9ac1a71bfabbb71af7
                    headers: {
                        "Content-Type":
                            "application/json"
                    },

                    body: JSON.stringify({
<<<<<<< HEAD
                        password: password
=======

                        password:
                            password

>>>>>>> 190d231e31b36d3987a34c9ac1a71bfabbb71af7
                    })

                }
            );


        const data =
            await response.json();


        console.log(
<<<<<<< HEAD
            "✅ Password analysis:",
=======
            "✅ CHECK RESPONSE:",
>>>>>>> 190d231e31b36d3987a34c9ac1a71bfabbb71af7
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
<<<<<<< HEAD
        // GENERATE AI SECURITY REPORT
        // ========================================

        await generateAIVerdict(data);


=======
        // GENERATE AI REPORT
        // ========================================

        console.log(
            "🤖 NOW CALLING AI ADVISOR..."
        );


        await generateAIVerdict(data);


        console.log(
            "✅ AI ADVISOR COMPLETED"
        );


>>>>>>> 190d231e31b36d3987a34c9ac1a71bfabbb71af7
    } catch (error) {

        console.error(
            "❌ CHECK ERROR:",
            error
        );


        if (aiVerdict) {

            aiVerdict.textContent =
                "Unable to complete security analysis.";

        }

<<<<<<< HEAD

=======
>>>>>>> 190d231e31b36d3987a34c9ac1a71bfabbb71af7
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
<<<<<<< HEAD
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
=======
>>>>>>> 190d231e31b36d3987a34c9ac1a71bfabbb71af7
    // SCORE
    // ========================================

    if (score) {

        score.textContent =
<<<<<<< HEAD
            `${currentScore}%`;
=======
            `${data.score || 0}%`;
>>>>>>> 190d231e31b36d3987a34c9ac1a71bfabbb71af7

    }


    // ========================================
<<<<<<< HEAD
    // SECURITY CIRCLE
    // ========================================

    updateSecurityCircle(
        currentScore
    );


    // ========================================
=======
>>>>>>> 190d231e31b36d3987a34c9ac1a71bfabbb71af7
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
<<<<<<< HEAD
            `${currentScore}%`;
=======
            `${data.score || 0}%`;
>>>>>>> 190d231e31b36d3987a34c9ac1a71bfabbb71af7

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

<<<<<<< HEAD

                    li.textContent =
                        suggestion;


=======
                    li.textContent =
                        suggestion;

>>>>>>> 190d231e31b36d3987a34c9ac1a71bfabbb71af7
                    tips.appendChild(li);

                }
            );

        } else {

            const li =
                document.createElement(
                    "li"
                );

<<<<<<< HEAD

            li.textContent =
                "Your password meets the current security checks.";


=======
            li.textContent =
                "Your password meets the current security checks.";

>>>>>>> 190d231e31b36d3987a34c9ac1a71bfabbb71af7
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
<<<<<<< HEAD
        // CALL FLASK AI API
        // ========================================

        console.log(
            "📡 Sending analysis to /api/ai-advisor"
=======
        // SEND DATA TO FLASK
        // ========================================

        console.log(
            "📡 Sending analysis to /api/ai-advisor..."
>>>>>>> 190d231e31b36d3987a34c9ac1a71bfabbb71af7
        );


        const response =
            await fetch(
                "/api/ai-advisor",
                {
                    method: "POST",
<<<<<<< HEAD
                    cache: "no-store",
=======

                    cache: "no-store",

>>>>>>> 190d231e31b36d3987a34c9ac1a71bfabbb71af7
                    headers: {
                        "Content-Type":
                            "application/json"
                    },

<<<<<<< HEAD
                    // Password is NOT sent here.
=======
>>>>>>> 190d231e31b36d3987a34c9ac1a71bfabbb71af7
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
<<<<<<< HEAD
            "📡 AI API status:",
=======
            "📡 AI API STATUS:",
>>>>>>> 190d231e31b36d3987a34c9ac1a71bfabbb71af7
            response.status
        );


        const result =
            await response.json();


        // ========================================
        // AI RESPONSE
        // ========================================

        console.log(
<<<<<<< HEAD
            "🤖 AI Advisor response:",
=======
            "🤖 AI RESPONSE:",
>>>>>>> 190d231e31b36d3987a34c9ac1a71bfabbb71af7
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

<<<<<<< HEAD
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
=======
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
>>>>>>> 190d231e31b36d3987a34c9ac1a71bfabbb71af7
            );


            if (aiVerdict) {

                aiVerdict.textContent =
<<<<<<< HEAD
                    result.ai_report ||
=======
>>>>>>> 190d231e31b36d3987a34c9ac1a71bfabbb71af7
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

<<<<<<< HEAD
=======
        console.log(
            "🚀 Kavach Pro script loaded."
        );


>>>>>>> 190d231e31b36d3987a34c9ac1a71bfabbb71af7
        if (
            passwordInput &&
            passwordInput.value.trim() === ""
        ) {

            resetCheckerUI();

        }

    }
<<<<<<< HEAD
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
=======
>>>>>>> 190d231e31b36d3987a34c9ac1a71bfabbb71af7
);