(() => {
    const buyBtn = document.getElementById("buy-now-btn");
    const packageInput = document.getElementById("check-package");
    const paymentInput = document.getElementById("check-payment");
    const termsCheckbox = document.getElementById("terms-checkbox");
    const termsInput = document.getElementById("check-terms");
    const userInput = document.getElementById("result-input"); // hidden input from user check
    const packageNameDisplay = document.querySelector(".package-selected .package-name");
    const packagePriceDisplay = document.querySelector(".package-price");

    // Toggle terms checkbox
    if (termsCheckbox) {
        const icon = termsCheckbox.querySelector("i");
        termsCheckbox.addEventListener("click", () => {
            const checked = icon.style.display === "flex";
            if (!checked) {
                icon.style.display = "flex";
                termsInput.value = "checked";
            } else {
                icon.style.display = "none";
                termsInput.value = "";
            }
            checkEnableBuy();
        });
    }

    // Selection helper
    const setSelection = (selector, hiddenInput, displayName = null, displayPrice = null) => {
        const elements = document.querySelectorAll(selector);
        elements.forEach(el => {
            el.addEventListener("click", () => {
                elements.forEach(e => e.classList.remove("selecting"));
                el.classList.add("selecting");

                const innerInput = el.querySelector("input[type='hidden']");
                hiddenInput.value = innerInput ? innerInput.value : "";

                if (displayName) {
                    const nameEl = el.querySelector(".item-name, .payment-name");
                    const priceEl = el.querySelector(".item-price");
                    displayName.textContent = nameEl ? nameEl.textContent : "No package selected";
                    displayPrice.textContent = priceEl ? priceEl.textContent : "$0.00";
                }
                checkEnableBuy();
            });
        });
    };

    setSelection(".grid-item .item", packageInput, packageNameDisplay, packagePriceDisplay);
    setSelection(".payment", paymentInput);

    function checkEnableBuy() {
        const ready =
            packageInput.value &&
            paymentInput.value &&
            termsInput.value &&
            userInput.value.trim() !== "";
        if (buyBtn) buyBtn.disabled = !ready;
    }

    const form = document.getElementById("checkForm");
    const resultBox = document.getElementById("check-result");

    if (form) {
        form.addEventListener("submit", async (e) => {
            e.preventDefault();
            const formData = new FormData(form);
            try {
                const res = await fetch("/api/check-player", { method: "POST", body: formData });
                const data = await res.json();

                if (data.success) {
                    resultBox.innerHTML = "Player Name: " + data.nickname;
                    userInput.value = data.nickname;
                } else {
                    resultBox.innerHTML = "Invalid User ID or Server ID";
                    userInput.value = "";
                }

                checkEnableBuy();

            } catch {
                resultBox.innerHTML = "Server Error";
                userInput.value = "";
                checkEnableBuy();
            }
        });
    }

})();

(() => {
    const form = document.getElementById("checkForm");
    const resultBox = document.getElementById("check-result");
    const resultInput = document.getElementById("result-input");

    if (!form) return;

    form.addEventListener("submit", async (e) => {
        e.preventDefault();

        const formData = new FormData(form);

        try {
            const res = await fetch("/api/check-player", {
                method: "POST",
                body: formData
            });

            const data = await res.json();

            if (data.success) {
                resultBox.innerHTML = "Player Name: " + data.nickname;
                resultInput.value = data.nickname;
            } else {
                resultBox.innerHTML = "Invalid User ID or Server ID";
                resultInput.value = "";
            }
        } catch {
            resultBox.innerHTML = "Server Error";
        }
    });
})();

(() => {

    const cartBtn = document.querySelector('.fav-cart');
    const popup = document.querySelector('.pop-display-fav-cart-game');
    const closeBtn = document.querySelector('.btn-close');

    if (!cartBtn || !popup) return;

    cartBtn.addEventListener('click', () => {
        popup.classList.add('active');
    });

    if (closeBtn) {
        closeBtn.addEventListener('click', () => {
            popup.classList.remove('active');
        });
    }

})();

(() => {
    document.addEventListener("DOMContentLoaded", () => {
        const buyBtn = document.getElementById("buy-now-btn");
        const form = document.getElementById("topup-form");
        const popup = document.querySelector(".pop-display-not-payment");

        // Stop if elements don't exist (prevents affecting other pages)
        if (!buyBtn || !form || !popup) return;

        const cancelBtn = popup.querySelector(".btn-cancel");
        const confirmBtn = popup.querySelector(".btn-confirm");

        if (!cancelBtn || !confirmBtn) return;

        buyBtn.addEventListener("click", () => {
            if (!buyBtn.disabled) {
                popup.style.display = "flex";
            }
        });

        cancelBtn.addEventListener("click", () => {
            popup.style.display = "none";
        });

        confirmBtn.addEventListener("click", (e) => {
            e.preventDefault();
            popup.style.display = "none";
            form.submit();
        });
    });
})();

document.querySelector("input[name='GameThumbnail']").addEventListener("change", function(e){
    const file = e.target.files[0]
    if(file){
        const reader = new FileReader()
        reader.onload = function(evt){
            document.getElementById("preview-image").src = evt.target.result
        }
        reader.readAsDataURL(file)
    }
})

document.querySelectorAll(".click-row").forEach(row=>{
    row.addEventListener("click", ()=>{
        window.location = row.dataset.url
    })
})


