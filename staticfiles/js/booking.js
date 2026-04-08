// booking.js

document.addEventListener('DOMContentLoaded', function () {
    const form = document.getElementById('booking-form');
    const formSteps = document.querySelectorAll('.form-step');
    const nextBtns = document.querySelectorAll('.btn-next');
    const prevBtns = document.querySelectorAll('.btn-prev');
    const stepIndicators = document.querySelectorAll('.step-indicator');

    let currentStep = 0;

    function showStep(index) {
        formSteps.forEach((step, i) => {
            step.classList.remove('active');
            stepIndicators[i].classList.remove('active');
            if (i < index) stepIndicators[i].classList.add('completed');
        });
        formSteps[index].classList.add('active');
        stepIndicators[index].classList.add('active');
        currentStep = index;
    }

    nextBtns.forEach(btn => {
        btn.addEventListener('click', () => {
            if (currentStep < formSteps.length - 1) showStep(currentStep + 1);
        });
    });

    prevBtns.forEach(btn => {
        btn.addEventListener('click', () => {
            if (currentStep > 0) showStep(currentStep - 1);
        });
    });

    // ---------------- Add/Remove Flight Legs ----------------
    const flightLegsContainer = document.getElementById('flight-legs');
    const addLegBtn = document.getElementById('add-leg');
    const totalFormsInput = document.querySelector('#id_form-TOTAL_FORMS');

    function updateFormIndices() {
        const legs = flightLegsContainer.querySelectorAll('.flight-leg');
        legs.forEach((leg, index) => {
            leg.querySelectorAll('input, select').forEach(input => {
                const nameParts = input.name.split('-');
                nameParts[1] = index;
                input.name = nameParts.join('-');
                input.id = 'id_' + input.name;
            });
        });
        totalFormsInput.value = legs.length;
        updateTotal();
    }

    addLegBtn.addEventListener('click', () => {
        const emptyForm = flightLegsContainer.querySelector('.flight-leg:last-child').cloneNode(true);
        emptyForm.querySelectorAll('input').forEach(input => input.value = '');
        flightLegsContainer.appendChild(emptyForm);
        updateFormIndices();
    });

    flightLegsContainer.addEventListener('click', e => {
        if (e.target.classList.contains('remove-leg')) {
            const legs = flightLegsContainer.querySelectorAll('.flight-leg');
            if (legs.length > 1) {
                e.target.closest('.flight-leg').remove();
                updateFormIndices();
            } else {
                alert('At least one leg is required.');
            }
        }
    });

    // ---------------- Calculate Total ----------------
    const totalAmountElement = document.getElementById('total-amount');
    const passengersAdults = document.getElementById('id_passengers_adults');
    const passengersChildren = document.getElementById('id_passengers_children');
    const passengersInfants = document.getElementById('id_passengers_infants');
    const tripTypeSelect = document.getElementById('id_trip_type');

    function updateTotal() {
        const legsCount = flightLegsContainer.querySelectorAll('.flight-leg').length;
        const adults = parseInt(passengersAdults.value) || 0;
        const children = parseInt(passengersChildren.value) || 0;
        const infants = parseInt(passengersInfants.value) || 0;
        const tripType = tripTypeSelect.value;

        let basePrice = 100; // Default per leg for domestic
        if (tripType === 'international') basePrice = 200;
        else if (tripType === 'holiday') basePrice = 150;

        const total = legsCount * (adults * basePrice + children * (basePrice * 0.5) + infants * (basePrice * 0.25));
        totalAmountElement.innerText = `$${total.toFixed(2)}`;

        if (paypalButtons) renderPayPal(total);
    }

    passengersAdults.addEventListener('input', updateTotal);
    passengersChildren.addEventListener('input', updateTotal);
    passengersInfants.addEventListener('input', updateTotal);
    tripTypeSelect.addEventListener('change', updateTotal);
    flightLegsContainer.addEventListener('input', updateTotal);
    addLegBtn.addEventListener('click', updateTotal);

    // ---------------- PayPal Integration ----------------
    let paypalButtons;
    const paypalContainer = document.getElementById('paypal-button-container');

    function renderPayPal(amount) {
        paypalContainer.innerHTML = ''; // Clear previous buttons

        paypalButtons = paypal.Buttons({
            style: { layout: 'vertical', color: 'blue', shape: 'rect', label: 'pay' },
            createOrder: function(data, actions) {
                return actions.order.create({
                    purchase_units: [{ amount: { value: amount.toFixed(2) } }]
                });
            },
            onApprove: function(data, actions) {
                return actions.order.capture().then(function(details) {
                    // After successful payment, submit the form via AJAX
                    const csrfToken = document.querySelector('[name=csrfmiddlewaretoken]').value;
                    const formData = new FormData(form);
                    fetch('/booking/', {
                        method: 'POST',
                        headers: { 'X-CSRFToken': csrfToken },
                        body: formData
                    })
                    .then(res => res.json())
                    .then(resp => {
                        if(resp.success){
                            window.location.href = '/success/';
                        } else {
                            alert('Booking failed. Please try again.');
                        }
                    })
                    .catch(err => {
                        console.error(err);
                        alert('Error processing booking.');
                    });
                });
            }
        });

        paypalButtons.render(paypalContainer);
    }

    // Initialize
    updateTotal();
});
