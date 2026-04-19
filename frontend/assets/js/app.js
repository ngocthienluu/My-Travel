const API_URL = "http://127.0.0.1:8000";
let map, marker, selectedCoords = null;

// --- 1. AUTH & KHỞI CHẠY ---
function checkAuth() {
    const token = localStorage.getItem('token');
    if (token) {
        document.getElementById('auth-section').classList.add('hidden');
        document.getElementById('app-section').classList.remove('hidden');
        setTimeout(() => { if (!map) initMap(); }, 300);
        fetchCategories();
        renderDashboard();
    } else {
        document.getElementById('auth-section').classList.remove('hidden');
        document.getElementById('app-section').classList.add('hidden');
    }
}

// --- 2. LOGIC BẢN ĐỒ & TÌM KIẾM ---
function initMap() {
    map = L.map('map', { tap: false, zoomControl: false }).setView([10.3488, 107.0991], 13);
    
    L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png').addTo(map);
    L.control.zoom({ position: 'bottomright' }).addTo(map);

    // TÍCH HỢP Ô TÌM KIẾM (SEARCH BOX)
    const geocoder = L.Control.geocoder({
        defaultMarkGeocode: false,
        placeholder: "Tìm địa điểm (Vd: Vũng Tàu...)",
        errorMessage: "Không tìm thấy địa chỉ."
    })
    .on('markgeocode', function(e) {
        const latlng = e.geocode.center;
        map.flyTo(latlng, 16); // Bay đến địa điểm tìm được
        
        // Tự động gán tọa độ vào biến lưu trữ
        selectedCoords = { lat: latlng.lat.toFixed(6), lng: latlng.lng.toFixed(6) };
        
        if (marker) marker.setLatLng(latlng);
        else marker = L.marker(latlng).addTo(map);
        
        marker.bindPopup(`<b>${e.geocode.name}</b>`).openPopup();
    })
    .addTo(map);

    setTimeout(() => { map.invalidateSize(); }, 800);

    // Click map thủ công
    map.on('click', (e) => {
        selectedCoords = { lat: e.latlng.lat.toFixed(6), lng: e.latlng.lng.toFixed(6) };
        if (marker) marker.setLatLng(e.latlng);
        else marker = L.marker(e.latlng).addTo(map);
    });
}

function focusPlace(lat, lng, name) {
    if (!map) return;
    map.flyTo([lat, lng], 17, { animate: true, duration: 1.5 });
    if (marker) marker.setLatLng([lat, lng]).bindPopup(`<b>${name}</b>`).openPopup();
    else marker = L.marker([lat, lng]).addTo(map).bindPopup(`<b>${name}</b>`).openPopup();
}

// --- 3. LOGIC CATEGORY ---
function toggleCategory(id) {
    const el = document.getElementById(`cat-group-${id}`);
    if (el) el.classList.toggle('active');
}

async function createCategory() {
    const name = prompt("Tên thư mục mới:");
    if (!name) return;
    const token = localStorage.getItem('token');
    await fetch(`${API_URL}/categories/`, {
        method: "POST",
        headers: { "Content-Type": "application/json", "Authorization": `Bearer ${token}` },
        body: JSON.stringify({ name })
    });
    fetchCategories();
    renderDashboard();
}

async function fetchCategories() {
    const token = localStorage.getItem('token');
    const res = await fetch(`${API_URL}/categories/me`, {
        headers: { "Authorization": `Bearer ${token}` }
    });
    if (res.status === 401) return logout();
    const categories = await res.json();
    const select = document.getElementById('category-select');
    select.innerHTML = categories.map(c => `<option value="${c.id}">${c.name}</option>`).join('');
}

// --- 4. LOGIC DASHBOARD & PLACE ---
async function renderDashboard() {
    const token = localStorage.getItem('token');
    const [catRes, placeRes] = await Promise.all([
        fetch(`${API_URL}/categories/me`, { headers: { "Authorization": `Bearer ${token}` } }),
        fetch(`${API_URL}/places/me`, { headers: { "Authorization": `Bearer ${token}` } })
    ]);
    const categories = await catRes.json();
    const allPlaces = await placeRes.json();
    const displayArea = document.getElementById('display-area');

    displayArea.innerHTML = categories.map(cat => {
        const filteredPlaces = allPlaces.filter(p => p.category_id === cat.id);
        return `
            <div class="category-item glass-panel overflow-hidden" id="cat-group-${cat.id}">
                <div onclick="toggleCategory(${cat.id})" class="p-4 flex justify-between items-center cursor-pointer hover:bg-slate-50 transition">
                    <div>
                        <h3 class="font-bold text-slate-800 text-sm italic underline decoration-blue-200">${cat.name}</h3>
                        <p class="text-[9px] text-blue-500 font-black uppercase tracking-tighter">${filteredPlaces.length} ĐỊA ĐIỂM</p>
                    </div>
                    <span class="chevron text-[10px] text-slate-400 transition-transform">▼</span>
                </div>
                <div class="content space-y-1">
                    ${filteredPlaces.map(p => `
                        <div onclick="focusPlace(${p.latitude}, ${p.longitude}, '${p.name}')" class="flex items-center justify-between p-3 rounded-xl bg-slate-50 hover:bg-blue-50 transition group cursor-pointer">
                            <div class="flex items-center gap-2">
                                <span class="text-xs">📍</span>
                                <h4 class="font-bold text-slate-700 text-[11px]">${p.name}</h4>
                            </div>
                            <button onclick="event.stopPropagation(); deletePlace(${p.id})" class="text-slate-300 hover:text-red-500 font-bold text-xs">✕</button>
                        </div>
                    `).join('')}
                </div>
            </div>
        `;
    }).join('');
}

async function addPlace() {
    const token = localStorage.getItem('token');
    const categoryId = document.getElementById('category-select').value;
    const name = document.getElementById('name').value;
    if (!name || !selectedCoords) return alert("Vui lòng nhập tên và chọn điểm trên map!");

    await fetch(`${API_URL}/places/`, {
        method: "POST",
        headers: { "Content-Type": "application/json", "Authorization": `Bearer ${token}` },
        body: JSON.stringify({
            name, latitude: selectedCoords.lat, longitude: selectedCoords.lng,
            description: document.getElementById('desc').value, category_id: parseInt(categoryId)
        })
    });
    document.getElementById('name').value = '';
    renderDashboard();
}

async function deletePlace(id) {
    if (!confirm("Xóa địa điểm này?")) return;
    const token = localStorage.getItem('token');
    await fetch(`${API_URL}/places/${id}`, { method: "DELETE", headers: { "Authorization": `Bearer ${token}` } });
    renderDashboard();
}

// --- AUTH ACTIONS ---
async function login() {
    const email = document.getElementById('auth-email').value;
    const password = document.getElementById('auth-password').value;
    const res = await fetch(`${API_URL}/auth/login`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ email, password })
    });
    if (res.ok) {
        const data = await res.json();
        localStorage.setItem('token', data.access_token);
        checkAuth();
    } else alert("Lỗi đăng nhập!");
}

async function register() {
    const email = document.getElementById('auth-email').value;
    const password = document.getElementById('auth-password').value;
    await fetch(`${API_URL}/users/`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ username: email.split('@')[0], email, password })
    });
    alert("Đã đăng ký!");
}

function logout() { localStorage.removeItem('token'); location.reload(); }

checkAuth();