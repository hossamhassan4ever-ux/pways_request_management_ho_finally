odoo.define('pways_request_management.hr_request_portal', function (require) {
'use strict';

// current date
var rpc = require('web.rpc');
var core = require('web.core');
var publicWidget = require('web.public.widget');
  
const arrivalDateInput = document.getElementById("request_date");
  if (arrivalDateInput)
  {   
   var today = new Date(); 
   var formattedToday = today.toISOString().slice(0, 10); 
   arrivalDateInput.value = formattedToday;
  }

// create_request_form portal
    require('web.dom_ready');
    var rpc = require('web.rpc');

    $('.send_info_request').on('click', function (ev) {
        var msg_form = $('form[name=create_request_form]');
        var request_info = msg_form.serializeArray();
        var msg_error = $("#request_error");
        var msg_success = $("#message_success");
        rpc.query({
            route: "/add/request",
            params: {
                data: request_info},
            }).then(function (result) {
                if (result.msg) {
                    msg_error.removeClass('d-none');
                    msg_error.html(result.msg);
                }
                if (result === true){
                    $('#myrequest').modal('hide');
                }
            return result
          });
    });

//  create_request_page website
    require('web.dom_ready');
    var rpc = require('web.rpc');

    $('.send_data_request').on('click', function (ev) {
        ev.preventDefault();
        var msg_form = $('form[name=create_request_page]');
        var request_info = msg_form.serializeArray();
        var msg_error = $("#request_error");
        var msg_success = $("#message_success");
        rpc.query({
            route: "/new/request_type",
            params: {
                data: request_info},
            }).then(function (result) {
                if (result.msg) {
                    msg_error.removeClass('d-none');
                    msg_error.html(result.msg);
                }
                if (result === true){
                    $('#mywebsiterequest').modal('hide');
                }
            return result
          });        
    });

// Loan
    $('#amount_field').hide();

    $('#request_selection').on('change', function(){
        var quantity = parseInt($('#request_selection').val());
        rpc.query({
            route: '/refrence2/product/',
            params: { product: quantity },
        }).then(function (result) {
        if (result === '') {
            $('#amount_field').hide();
        } else if (result === 'loan' || result === 'advance_salary') {
            $('#amount_field').show();
        } else {
            $('#amount_field').hide();
        }
        }); 
        
    });

// startdate and enddate
    $('#start_date').hide();
    $('#start_date_lable').hide();
    $('#end_date').hide();
    $('#end_date_lable').hide();

    $('#request_selection').on('change', function(){
        var quantity = parseInt($('#request_selection').val());
        rpc.query({
            route: '/refrence2/product/',
            params: { product: quantity },
        }).then(function (result) {
            if (result === '') {
                $('#start_date').hide();
                $('#start_date_lable').hide();
                $('#end_date').hide();
                $('#end_date_lable').hide();
            } else if (result === 'leave') {
                $('#start_date').show();
                $('#start_date_lable').show();
                $('#end_date').show();
                $('#end_date_lable').show();
            } else {
                $('#start_date').hide();
                $('#start_date_lable').hide();
                $('#end_date').hide();
                $('#end_date_lable').hide();
            }
        }); 
    });
});