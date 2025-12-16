/**
 * Vigenère Cipher - Frontend JavaScript
 */

// ==================== Config ====================
const API_URL = window.location.origin + '/api';

// ==================== DOM Elements ====================
const inputText = document.getElementById('inputText');
const keyInput = document.getElementById('keyInput');
const outputText = document.getElementById('outputText');
const status = document.getElementById('status');
const encryptBtn = document.getElementById('encryptBtn');
const decryptBtn = document.getElementById('decryptBtn');
const clearBtn = document.getElementById('clearBtn');
const swapBtn = document.getElementById('swapBtn');
const copyBtn = document.getElementById('copyBtn');

// ==================== Status Functions ====================
function showStatus(message, type = 'info') {
    status.textContent = message;
    status.className = `status ${type}`;
}

function clearStatus() {
    status.textContent = '';
    status.className = 'status';
}

// ==================== API Functions ====================
async function callAPI(endpoint, text, key) {
    try {
        const response = await fetch(`${API_URL}/${endpoint}`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ text, key }),
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.detail || 'API Error');
        }

        return data;
    } catch (error) {
        throw error;
    }
}

// ==================== Validation ====================
function validateInputs() {
    if (!inputText.value.trim()) {
        showStatus('❌ กรุณาใส่ข้อความ', 'error');
        inputText.focus();
        return false;
    }

    if (!keyInput.value.trim()) {
        showStatus('❌ กรุณาใส่ Key', 'error');
        keyInput.focus();
        return false;
    }

    const cleanKey = keyInput.value.replace(/[^a-zA-Z]/g, '');
    if (!cleanKey) {
        showStatus('❌ Key ต้องเป็นตัวอักษร A-Z', 'error');
        keyInput.focus();
        return false;
    }

    return true;
}

// ==================== Actions ====================
async function encrypt() {
    if (!validateInputs()) return;

    encryptBtn.disabled = true;
    document.body.classList.add('loading');
    showStatus('⏳ กำลังเข้ารหัส...', 'info');

    try {
        const result = await callAPI('encrypt', inputText.value, keyInput.value);
        outputText.value = result.result;
        showStatus('✅ เข้ารหัสสำเร็จ!', 'success');
    } catch (error) {
        showStatus(`❌ ${error.message}`, 'error');
    } finally {
        encryptBtn.disabled = false;
        document.body.classList.remove('loading');
    }
}

async function decrypt() {
    if (!validateInputs()) return;

    decryptBtn.disabled = true;
    document.body.classList.add('loading');
    showStatus('⏳ กำลังถอดรหัส...', 'info');

    try {
        const result = await callAPI('decrypt', inputText.value, keyInput.value);
        outputText.value = result.result;
        showStatus('✅ ถอดรหัสสำเร็จ!', 'success');
    } catch (error) {
        showStatus(`❌ ${error.message}`, 'error');
    } finally {
        decryptBtn.disabled = false;
        document.body.classList.remove('loading');
    }
}

function clearAll() {
    inputText.value = '';
    keyInput.value = '';
    outputText.value = '';
    showStatus('🧹 ล้างข้อมูลแล้ว', 'warning');
    inputText.focus();
}

function swapText() {
    const temp = inputText.value;
    inputText.value = outputText.value;
    outputText.value = temp;
    showStatus('🔄 สลับข้อความแล้ว', 'warning');
}

async function copyOutput() {
    if (!outputText.value) {
        showStatus('⚠️ ไม่มีข้อความให้คัดลอก', 'warning');
        return;
    }

    try {
        await navigator.clipboard.writeText(outputText.value);
        showStatus('📋 คัดลอกแล้ว!', 'info');
    } catch (error) {
        // Fallback for older browsers
        outputText.select();
        document.execCommand('copy');
        showStatus('📋 คัดลอกแล้ว!', 'info');
    }
}

// ==================== Key Input Filter ====================
function filterKey(e) {
    const filtered = e.target.value.replace(/[^a-zA-Z]/g, '');
    if (e.target.value !== filtered) {
        e.target.value = filtered;
        showStatus('⚠️ Key ต้องเป็น A-Z เท่านั้น', 'warning');
    }
}

// ==================== Event Listeners ====================
encryptBtn.addEventListener('click', encrypt);
decryptBtn.addEventListener('click', decrypt);
clearBtn.addEventListener('click', clearAll);
swapBtn.addEventListener('click', swapText);
copyBtn.addEventListener('click', copyOutput);
keyInput.addEventListener('input', filterKey);

// Keyboard shortcuts
document.addEventListener('keydown', (e) => {
    // Ctrl/Cmd + Enter = Encrypt
    if ((e.ctrlKey || e.metaKey) && e.key === 'Enter') {
        e.preventDefault();
        encrypt();
    }
    
    // Ctrl/Cmd + Shift + Enter = Decrypt
    if ((e.ctrlKey || e.metaKey) && e.shiftKey && e.key === 'Enter') {
        e.preventDefault();
        decrypt();
    }
    
    // Escape = Clear
    if (e.key === 'Escape') {
        clearAll();
    }
});

// ==================== Init ====================
console.log('🔐 Vigenère Cipher loaded');
console.log('Keyboard shortcuts:');
console.log('  Ctrl+Enter = Encrypt');
console.log('  Ctrl+Shift+Enter = Decrypt');
console.log('  Escape = Clear');