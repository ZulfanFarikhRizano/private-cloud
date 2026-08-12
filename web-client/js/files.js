document.getElementById('uploadForm')?.addEventListener('submit', async (e) => {
    e.preventDefault();
    const fileInput = document.getElementById('fileInput');
    if (!fileInput.files[0]) return;

    const formData = new FormData();
    formData.append('file', fileInput.files[0]);

    const res = await apiFetch('/files/upload', {
        method: 'POST',
        body: formData
    });

    if (res.ok) {
        alert('File berhasil diunggah ke cloud & dicatat di ledger blockchain!');
        fileInput.value = '';
    } else {
        alert('Gagal mengunggah file.');
    }
});