document.addEventListener("DOMContentLoaded", () => {
    const display = document.getElementById("display");
    const expressionEl = document.getElementById("expression");
    const historySection = document.getElementById("history-section");
    const historyList = document.getElementById("history-list");
    const historyToggle = document.getElementById("history-toggle");
    const historyClear = document.getElementById("history-clear");

    let currentInput = "0";
    let fullExpression = "";
    let shouldResetOnNextInput = false;
    let openParens = 0;
    let history = JSON.parse(localStorage.getItem("calcHistory") || "[]");

    // ===== Display =====
    function updateDisplay() {
        display.textContent = currentInput;
        display.classList.toggle("shrink", currentInput.length > 10);
        expressionEl.textContent = fullExpression;

        // auto-scroll to the right
        display.scrollLeft = display.scrollWidth;
        expressionEl.scrollLeft = expressionEl.scrollWidth;
    }

    // ===== Button Handlers =====
    function handleNumber(value) {
        if (shouldResetOnNextInput) {
            currentInput = "";
            shouldResetOnNextInput = false;
        }
        if (currentInput === "0" && value !== ".") {
            currentInput = value;
        } else {
            currentInput += value;
        }
        updateDisplay();
    }

    function handleDecimal() {
        if (shouldResetOnNextInput) {
            currentInput = "0";
            shouldResetOnNextInput = false;
        }

        // Find the last number segment (after the last operator)
        const lastSegment = currentInput.split(/[\+\-\*\/\(\)]/).pop() || "";
        if (!lastSegment.includes(".")) {
            currentInput += ".";
        }
        updateDisplay();
    }

    function handleOperator(op) {
        if (shouldResetOnNextInput) {
            shouldResetOnNextInput = false;
        }

        const lastChar = currentInput.slice(-1);

        // Replace operator if the last char is already an operator
        if (["+", "-", "*", "/"].includes(lastChar)) {
            currentInput = currentInput.slice(0, -1) + op;
        } else {
            currentInput += op;
        }
        updateDisplay();
    }

    function handleParentheses() {
        if (shouldResetOnNextInput) {
            currentInput = "";
            shouldResetOnNextInput = false;
        }

        const lastChar = currentInput.slice(-1);

        // Add opening paren
        if (
            currentInput === "0" ||
            currentInput === "" ||
            ["+", "-", "*", "/", "("].includes(lastChar)
        ) {
            if (currentInput === "0") currentInput = "";
            currentInput += "(";
            openParens++;
        }
        // Add closing paren
        else if (openParens > 0) {
            currentInput += ")";
            openParens--;
        }
        updateDisplay();
    }

    function handleClear() {
        currentInput = "0";
        fullExpression = "";
        shouldResetOnNextInput = false;
        openParens = 0;
        display.classList.remove("error");
        updateDisplay();
    }

    function handleBackspace() {
        if (shouldResetOnNextInput) {
            handleClear();
            return;
        }
        if (currentInput.length > 1) {
            const removed = currentInput.slice(-1);
            if (removed === "(") openParens--;
            if (removed === ")") openParens++;
            currentInput = currentInput.slice(0, -1);
        } else {
            currentInput = "0";
        }
        updateDisplay();
    }

    async function handleEquals() {
        if (shouldResetOnNextInput || currentInput === "0") return;

        // Close any open parens
        let expr = currentInput;
        while (openParens > 0) {
            expr += ")";
            openParens--;
        }

        // Replace display symbols with eval-compatible operators
        const serverExpr = expr
            .replace(/×/g, "*")
            .replace(/÷/g, "/")
            .replace(/−/g, "-");

        try {
            const response = await fetch("/calculate", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({ expression: serverExpr }),
            });

            const data = await response.json();

            if (data.error) {
                fullExpression = expr + " =";
                currentInput = data.error;
                display.classList.add("error");
            } else {
                fullExpression = expr + " =";
                currentInput = data.result;
                display.classList.remove("error");
                addToHistory(expr, data.result);
            }

            shouldResetOnNextInput = true;
            updateDisplay();
        } catch {
            fullExpression = expr + " =";
            currentInput = "Connection error";
            display.classList.add("error");
            shouldResetOnNextInput = true;
            updateDisplay();
        }
    }

    // ===== History =====
    function addToHistory(expr, result) {
        history.unshift({ expression: expr, result: result });
        if (history.length > 20) history.pop();
        localStorage.setItem("calcHistory", JSON.stringify(history));
        renderHistory();
    }

    function renderHistory() {
        if (history.length === 0) {
            historyList.innerHTML =
                '<div class="history-empty">No calculations yet</div>';
            return;
        }

        historyList.innerHTML = history
            .map(
                (item, i) =>
                    `<div class="history-item" data-index="${i}">
                        <div class="history-expression">${item.expression}</div>
                        <div class="history-result">= ${item.result}</div>
                    </div>`
            )
            .join("");

        // Click to reuse a history result
        historyList.querySelectorAll(".history-item").forEach((el) => {
            el.addEventListener("click", () => {
                const idx = parseInt(el.dataset.index);
                currentInput = history[idx].result;
                fullExpression = "";
                shouldResetOnNextInput = true;
                updateDisplay();
            });
        });
    }

    historyToggle.addEventListener("click", () => {
        historySection.classList.toggle("open");
    });

    historyClear.addEventListener("click", () => {
        history = [];
        localStorage.removeItem("calcHistory");
        renderHistory();
    });

    // ===== Ripple Effect =====
    function createRipple(e, btn) {
        const circle = document.createElement("span");
        const diameter = Math.max(btn.clientWidth, btn.clientHeight);
        const radius = diameter / 2;
        const rect = btn.getBoundingClientRect();

        circle.style.width = circle.style.height = `${diameter}px`;
        circle.style.left = `${e.clientX - rect.left - radius}px`;
        circle.style.top = `${e.clientY - rect.top - radius}px`;
        circle.classList.add("ripple");

        // Remove any existing ripple
        const existing = btn.querySelector(".ripple");
        if (existing) existing.remove();

        btn.appendChild(circle);
        setTimeout(() => circle.remove(), 500);
    }

    // ===== Event Delegation =====
    document.querySelector(".buttons-grid").addEventListener("click", (e) => {
        const btn = e.target.closest(".btn");
        if (!btn) return;

        createRipple(e, btn);

        const action = btn.dataset.action;
        const value = btn.dataset.value;

        switch (action) {
            case "number":
                handleNumber(value);
                break;
            case "decimal":
                handleDecimal();
                break;
            case "operator":
                handleOperator(value);
                break;
            case "parentheses":
                handleParentheses();
                break;
            case "clear":
                handleClear();
                break;
            case "backspace":
                handleBackspace();
                break;
            case "equals":
                handleEquals();
                break;
        }
    });

    // ===== Keyboard Support =====
    document.addEventListener("keydown", (e) => {
        const key = e.key;

        if (/^[0-9]$/.test(key)) {
            handleNumber(key);
        } else if (key === ".") {
            handleDecimal();
        } else if (["+", "-", "*", "/"].includes(key)) {
            e.preventDefault();
            handleOperator(key);
        } else if (key === "Enter" || key === "=") {
            e.preventDefault();
            handleEquals();
        } else if (key === "Backspace") {
            handleBackspace();
        } else if (key === "Escape" || key === "Delete") {
            handleClear();
        } else if (key === "(" || key === ")") {
            handleParentheses();
        }
    });

    // ===== Init =====
    renderHistory();
    updateDisplay();
});
