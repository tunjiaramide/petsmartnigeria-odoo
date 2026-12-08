/* Payment page: the client's mandatory order acknowledgements and shipment insurance choice
   (#pm-order-ack, views/policy_templates.xml). The payment button stays disabled until both
   boxes are ticked and an insurance option is chosen; the answers go to the server with the
   payment request, where they are checked again and recorded (controllers/checkout.py). */
import { patch } from '@web/core/utils/patch';
import { registry } from '@web/core/registry';
import { Interaction } from '@web/public/interaction';
import { PaymentButton } from '@payment/interactions/payment_button';
import { PaymentForm } from '@payment/interactions/payment_form';

function readAck() {
    const box = document.querySelector('#pm-order-ack');
    if (!box) {
        return null;
    }
    const insurance = box.querySelector('input[name="petmart_insurance"]:checked');
    return {
        review: box.querySelector('input[name="petmart_review"]').checked,
        terms: box.querySelector('input[name="petmart_terms"]').checked,
        insurance: insurance ? insurance.value : '',
    };
}

function ackComplete() {
    const ack = readAck();
    return !ack || (ack.review && ack.terms && !!ack.insurance);
}

class OrderAcknowledgements extends Interaction {
    static selector = '#pm-order-ack';
    dynamicContent = {
        'input': { 't-on-change': this.onChange },
    };

    setup() {
        this.hint = this.el.querySelector('[data-pm-ack-hint]');
    }

    start() {
        // a cart with nothing to pay is confirmed by a plain form: send the answers with it
        const freeForm = document.querySelector('form[name="o_wsale_confirm_order"]');
        if (freeForm) {
            this.addListener(freeForm, 'submit', this.onFreeSubmit);
        }
        this.onChange();
    }

    onChange() {
        const complete = ackComplete();
        this.hint.classList.toggle('d-none', complete);
        this.env.bus.trigger(complete ? 'enablePaymentButton' : 'disablePaymentButton');
    }

    onFreeSubmit(ev) {
        const ack = readAck();
        if (!ackComplete()) {
            ev.preventDefault();
            return;
        }
        for (const [name, value] of [['petmart_review', '1'], ['petmart_terms', '1'], ['petmart_insurance', ack.insurance]]) {
            const input = Object.assign(document.createElement('input'), { type: 'hidden', name, value });
            ev.currentTarget.appendChild(input);
        }
    }
}

registry.category('public.interactions').add('petmart_wholesale.order_acknowledgements', OrderAcknowledgements);

patch(PaymentButton.prototype, {
    _canSubmit() {
        return super._canSubmit() && ackComplete();
    },
});

patch(PaymentForm.prototype, {
    _prepareTransactionRouteParams() {
        const params = super._prepareTransactionRouteParams();
        const ack = readAck();
        if (ack) {
            params.petmart_ack = ack;
        }
        return params;
    },
});
