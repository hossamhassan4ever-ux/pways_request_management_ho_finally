/** @odoo-module **/

import publicWidget from "@web/legacy/js/public/public_widget";
import { rpc } from "@web/core/network/rpc";

publicWidget.registry.WebsiteRequestView = publicWidget.Widget.extend({
    selector: '#mywebsiterequest',
    events: {
        'click .send_data_request': '_onClickSendRequest',
        'change #request_selection': '_onChangeRequestSelection',
    },

    start() {
        const arrivalDateInput = this.el.querySelector("#request_date");
        if (arrivalDateInput) {
            const today = new Date();
            arrivalDateInput.value = today.toISOString().slice(0, 10);
        }
        return this._super(...arguments);
    },

    async _onClickSendRequest(ev) {
        ev.preventDefault();

        const msg_form = this.el.querySelector('form[name="create_request_page"]');
        const request_info = $(msg_form).serializeArray(); 
        const msg_error = this.el.querySelector("#request_error");

        const result = await rpc("/new/request_type",{ data: request_info });

        if (result.msg) {
            msg_error.classList.remove('d-none');
            msg_error.innerHTML = result.msg;
        }
        if (result === true) {
            $('#mywebsiterequest').modal('hide');
        }
    },

    async _onChangeRequestSelection(ev) {
        const quantity = parseInt(ev.target.value);

        const result = await rpc('/refrence2/product/',{ product: quantity });

        const amountField = this.el.querySelector('#amount_field');
        const startDate = this.el.querySelector('#start_date');
        const startDateLabel = this.el.querySelector('#start_date_lable');
        const endDate = this.el.querySelector('#end_date');
        const endDateLabel = this.el.querySelector('#end_date_lable');

        if (result === 'loan' || result === 'advance_salary') {
            amountField.classList.remove('d-none');
        } else {
            amountField.classList.add('d-none');
        }

        if (result === 'leave') {
            startDate.classList.remove('d-none');
            startDateLabel.classList.remove('d-none');
            endDate.classList.remove('d-none');
            endDateLabel.classList.remove('d-none');
        } else {
            startDate.classList.add('d-none');
            startDateLabel.classList.add('d-none');
            endDate.classList.add('d-none');
            endDateLabel.classList.add('d-none');
        }
    },
});
