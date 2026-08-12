async function verifyChain() {
    const res = await apiFetch('/auditor/verify');
    const data = await res.json();
    
    const statusDiv = document.getElementById('auditStatus');
    statusDiv.style.display = 'block';
    
    if (data.is_valid) {
        statusDiv.style.backgroundColor = '#d1fae5';
        statusDiv.style.color = '#065f46';
        statusDiv.innerText = "VERIFIKASI SUKSES: " + data.message;
    } else {
        statusDiv.style.backgroundColor = '#fee2e2';
        statusDiv.style.color = '#991b1b';
        statusDiv.innerText = "PERINGATAN INTEGRITAS: " + data.message;
    }
}