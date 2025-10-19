const display = document.getElementById('display');
const buttons = document.querySelectorAll('.btn');
const themeToggle = document.getElementById('themeToggle');

let currentInput = '';

buttons.forEach(button => {
    button.addEventListener('click', () => {
        const value = button.getAttribute('data-value');
        if (value === 'C') {
            currentInput = '';
            updateDisplay();
        } else if (value === '=') {
            try {
                currentInput = eval(currentInput).toString();
            } catch (e) {
                currentInput = 'Error';
            }
            updateDisplay();
        } else {
            if (currentInput === 'Error') currentInput = '';
            currentInput += value;
            updateDisplay();
        }
    });
});

function updateDisplay() {
    display.value = currentInput;
}

// Theme Toggle
if (themeToggle) {
    themeToggle.addEventListener('click', () => {
        document.body.classList.toggle('dark');
        themeToggle.textContent = document.body.classList.contains('dark') ? 'Light Mode' : 'Dark Mode';
    });
    // Set default text
    themeToggle.textContent = 'Dark Mode';
}
