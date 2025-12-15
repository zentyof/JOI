document.addEventListener('DOMContentLoaded', function() {
    const content = document.getElementById('content');

    // Telegram Web App
    if (window.Telegram && window.Telegram.WebApp) {
        const webApp = window.Telegram.WebApp;
        webApp.ready();
        const user = webApp.initDataUnsafe.user;
        if (user) {
            document.getElementById('userName').textContent = user.first_name;
            // Load user data
            loadUserData();
        }
    }

    function loadUserData() {
        // Mock data
        document.getElementById('daysLeft').textContent = '30';
    }

    window.showSubscription = function() {
        content.innerHTML = `
            <h2>Тарифные планы</h2>
            <div class="tariffs">
                <div class="tariff">
                    <h3>1 месяц</h3>
                    <p>299 ₽</p>
                    <button onclick="buyPlan('1month')">Купить</button>
                </div>
                <div class="tariff">
                    <h3>3 месяца</h3>
                    <p>699 ₽</p>
                    <button onclick="buyPlan('3month')">Купить</button>
                </div>
                <div class="tariff">
                    <h3>6 месяцев</h3>
                    <p>1299 ₽</p>
                    <button onclick="buyPlan('6month')">Купить</button>
                </div>
                <div class="tariff">
                    <h3>12 месяцев</h3>
                    <p>2299 ₽</p>
                    <button onclick="buyPlan('12month')">Купить</button>
                </div>
            </div>
        `;
    };

    window.showConfig = function() {
        content.innerHTML = `
            <h2>Конфигурация</h2>
            <p>Нажмите на ссылку ниже, чтобы открыть в v2raytun:</p>
            <a href="v2raytun://import?url=vless://..." class="config-link">Импортировать конфигурацию</a>
        `;
    };

    window.showReferral = function() {
        content.innerHTML = `
            <h2>Реферальная система</h2>
            <p>Приглашайте друзей и получайте бонусы!</p>
            <a href="https://t.me/joivpn_bot?start=ref123" class="referral-link">Пригласить друга</a>
        `;
    };

    window.showInstructions = function() {
        content.innerHTML = `
            <div class="instructions">
                <h2>Инструкции по подключению</h2>
                <ol>
                    <li>Установите приложение v2raytun из App Store или Google Play.</li>
                    <li>Перейдите в раздел "Конфигурация" и нажмите "Импортировать".</li>
                    <li>Выберите сервер и подключитесь.</li>
                    <li>Наслаждайтесь свободным интернетом!</li>
                </ol>
            </div>
        `;
    };

    window.buyPlan = function(plan) {
        alert(`Покупка плана: ${plan}`);
        // Integrate payment
    };
});