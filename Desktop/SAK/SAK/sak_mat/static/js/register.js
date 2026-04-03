
// translator
async function transliterate(text) {
    const url = `https://inputtools.google.com/request?text=${text}&itc=mr-t-i0-und&num=1&cp=0&cs=1&ie=utf-8&oe=utf-8&app=demopage`;
    try {
        const response = await fetch(url);
        const data = await response.json();
        if (data[0] === 'SUCCESS') {
            return data[1][0][1][0]; // Returns the first Marathi suggestion
        }
    } catch (e) {
        console.error("Transliteration failed", e);
    }
    return text;
}

const inputIds = ['first_name', 'middle_name', 'last_name'];

inputIds.forEach(id => {
    const el = document.getElementById(id);
    el.addEventListener('keydown', async (e) => {
        // Trigger translation when user presses Space or Enter
        if (e.key === ' ' || e.key === 'Enter') {
            const words = el.value.split(' ');
            const lastWord = words[words.length - 1];
            
            if (lastWord.length > 0) {
                const translated = await transliterate(lastWord);
                words[words.length - 1] = translated;
                el.value = words.join(' ') + (e.key === ' ' ? ' ' : '');
                e.preventDefault(); // Prevent double spacing
            }
        }
    });
});

// age calculator
document.addEventListener("DOMContentLoaded", function () {

    const birthInput = document.getElementById("birthdate");
    const ageInput = document.getElementById("age");

    if (birthInput && ageInput) {
        birthInput.addEventListener("change", function () {
            const birthDate = new Date(this.value);
            const today = new Date();

            let age = today.getFullYear() - birthDate.getFullYear();
            const monthDiff = today.getMonth() - birthDate.getMonth();

            if (
                monthDiff < 0 ||
                (monthDiff === 0 && today.getDate() < birthDate.getDate())
            ) {
                age--;
            }

            if (!isNaN(age) && age > 0) {
                ageInput.value = age;
            } else {
                ageInput.value = "";
            }
        });
    }
});

// <!-- for success form submission -->
document.addEventListener("DOMContentLoaded", function () {

    const form = document.getElementById("registerForm");
    const loader = document.getElementById("page-loader");
    const submitBtn = document.getElementById("submitBtn");

    if (!form) return;

    form.addEventListener("submit", async function (e) {
        e.preventDefault(); // stop normal submit

        const formData = new FormData(form);

        // FRONTEND VALIDATION (quick)
        const age = parseInt(formData.get("age"), 10);
        if (isNaN(age) || age < 21) {
            showToast("नोंदणीसाठी वय किमान २१ वर्षे असणे आवश्यक आहे.", "error");
            return;
        }

        // START LOADER
        loader.classList.add("active");
        submitBtn.classList.add("loading");

        try {
            const response = await fetch(form.action, {
                method: "POST",
                headers: {
                    "X-CSRFToken": formData.get("csrfmiddlewaretoken")
                },
                body: formData
            });

            const data = await response.json();

            loader.style.width = "100%";

            if (data.success) {
                showToast(data.message, "success");
                form.reset();
            } else {
                showToast(data.message, "error");
            }

        } catch (error) {
            showToast("सर्व्हर त्रुटी. कृपया पुन्हा प्रयत्न करा.", "error");
        } finally {
            setTimeout(() => {
                loader.classList.remove("active");
                loader.style.width = "0%";
                submitBtn.classList.remove("loading");
            }, 800);
        }
    });
});