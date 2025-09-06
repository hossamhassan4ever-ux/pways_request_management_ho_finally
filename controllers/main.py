from odoo import http, fields, SUPERUSER_ID, _
from odoo.http import request
import operator
from odoo.exceptions import ValidationError

class RequestController(http.Controller):

    # Route لإرجاع البيانات الأساسية (backend JSON) - MODIFIED: auth="public"
    @http.route(['/request'], type='json', auth="public")
    def request_get_data(self, **kwargs):
        # جلب البيانات من قاعدة البيانات باستخدام sudo() لأن public ما عندها صلاحيات
        request_id = request.env['request.request'].sudo().search([])
        request_type_id = request.env['hr.request.type'].sudo().search([])
        employee_id = request.env['hr.employee'].sudo().search([])

        return {
            'requests_ids': [(r.id, r.name) for r in request_id],
            'requests_type_id': [(t.id, t.name) for t in request_type_id],
            'employee_id': [(e.id, e.name) for e in employee_id],
        }

    # Route لإنشاء request جديد - MODIFIED: auth='public'
    @http.route('/new/request_type', type='json', auth='public')
    def create_request_by_page(self, data):
        # جلب البيانات من payload
        request_selection, request_date, description_request, amount, start_date, end_date, your_details, employe_id = operator.itemgetter(
            'request_selection', 'request_date', 'description_request', 'amount', 'start_date', 'end_date', 'your_details', 'employe_id'
        )({f['name']: f['value'] for f in data})

        request_type = request.env['hr.request.type'].sudo().browse(int(request_selection)) if request_selection else None

        # التحقق من صحة البيانات
        if not request_selection:
            return {'title': _('Send info'), 'msg': "Please Enter Request Type"}
        if not request_date:
            return {'title': _('Send info'), 'msg': "Please Enter Request Date"}
        if not description_request:
            return {'title': _('Send info'), 'msg': "Please Enter Description"}
        if not your_details:
            return {'title': _('Send info'), 'msg': "Please Enter Your Details"}
        if request_type and request_type.types in ['loan', 'advance_salary'] and not amount:
            return {'title': _('Send info'), 'msg': "Please Enter Amount"}
        if request_type and request_type.types == 'leave':
            if not start_date:
                return {'title': _('Send info'), 'msg': "Please Enter Start Date"}
            if not end_date:
                return {'title': _('Send info'), 'msg': "Please Enter End Date"}

        # تحويل التواريخ
        request_date = fields.Date.from_string(request_date)
        start_date = fields.Date.from_string(start_date) if start_date else None
        end_date = fields.Date.from_string(end_date) if end_date else None

        # تحديد الموظف
        if not employe_id:
            employee = request.env.user.employee_id
            employe_id = employee.id
            department = employee.department_id.id if employee.department_id else False
            job = employee.job_id.id if employee.job_id else False
        else:
            employee = request.env['hr.employee'].sudo().browse(int(employe_id))
            department = employee.department_id.id if employee.department_id else False
            job = employee.job_id.id if employee.job_id else False

        vals = {
            'employee_id': employe_id,
            'department_id': department,
            'job_id': job,
            'reqest_date': request_date,
            'type_id': int(request_selection),
            'state': 'draft',
            'description': description_request,
            'start_date': start_date,
            'end_date': end_date,
            'amount': amount,
            'your_details': your_details,
        }

        # إنشاء الطلب مع التعامل مع ValidationError
        try:
            request.env['request.request'].sudo().create(vals)  # MODIFIED: sudo() للتأكد من الصلاحيات
        except ValidationError as e:
            request.env.cr.rollback()
            return {'title': _('Send info'), 'msg': e.args[0]}

        return {'success': True}

    # Route للتحقق من نوع المنتج - MODIFIED: auth="public"
    @http.route(['/refrence2/product/'], type='json', auth="public")
    def check_products_onchange(self, product, **kw):
        product_record = request.env['hr.request.type'].sudo().browse(int(product))  # MODIFIED: sudo()
        return {'type': product_record.types} if product_record else {}





# from odoo import http
# from odoo.http import request
# import base64
# import operator
# from odoo import fields, http, SUPERUSER_ID, _
# from odoo.exceptions import AccessError, MissingError, ValidationError
#
#
#
# class RequestController(http.Controller):
#
#     @http.route(['/request',], type='http', auth="public", website=True)
#     def request_get_data(self, message=None, **kwargs):
#         request_id = request.env['request.request'].sudo().search([])
#         request_type_id = request.env['hr.request.type'].sudo().search([])
#         employee_id = request.env['hr.employee'].sudo().search([])
#         values = {  'requests_ids': request_id,
#                     'requests_type_id' : request_type_id,
#                     'employee_id' : employee_id }
#         return request.render("pways_request_management.request_website_page",values)
#
#     @http.route('/new/request_type', type='json', auth='public')
#     def create_request_by_page(self, data):
#         request_selection, request_date, description_request, amount, start_date, end_date, your_details, employe_id = operator.itemgetter('request_selection', 'request_date', 'description_request', 'amount', 'start_date', 'end_date', 'your_details', 'employe_id')({f['name']: f['value'] for f in data})
#         request_type = request.env['hr.request.type'].sudo().search([('id','=', request_selection)])
#         if not request_selection:
#             return {'title': _('Send info'), 'msg': "Please Enter Request Type"}
#         if not request_date:
#             return {'title': _('Send info'), 'msg': "Please Enter Request Date"}
#         if not description_request:
#             return {'title': _('Send info'), 'msg': "Please Enter Description"}
#         if not your_details:
#             return {'title': _('Send info'), 'msg': "Please Enter Your Details"}
#         if request_type.types == 'loan' or request_type.types == 'advance_salary':
#             if not amount:
#                 return {'title': _('Send info'), 'msg': "Please Enter Amount"}
#         if request_type.types == 'leave':
#             if not start_date:
#                 return {'title': _('Send info'), 'msg': "Please Enter Start Date"}
#         if request_type.types == 'leave':
#             if not end_date:
#                 return {'title': _('Send info'), 'msg': "Please Enter End Date"}
#
#         request_date = fields.Date.from_string(request_date)
#         start_date = fields.Date.from_string(start_date)
#         end_date = fields.Date.from_string(end_date)
#
#         if not employe_id:
#             employee_id = request.env.user.employee_id
#             employe_id = employee_id.id
#             department = employee_id.department_id.id if employee_id.department_id else False
#             job = employee_id.job_id.id if employee_id.job_id else False
#         else:
#             employee_id = int(employe_id)
#             employee = request.env['hr.employee'].sudo().browse(employee_id)
#             department = employee.department_id.id if employee.department_id else False
#             job = employee.job_id.id if employee.job_id else False
#
#         vals = {
#                 'employee_id' : employe_id,
#                 'department_id' : department,
#                 'job_id' : job,
#                 'reqest_date' : request_date,
#                 'type_id' : int(request_selection),
#                 'state' : 'draft',
#                 'description' : description_request,
#                 'start_date' : start_date,
#                 'end_date' : end_date,
#                 'amount' : amount,
#                 'your_details': your_details}
#         try:
#             request_id = request.env['request.request'].sudo().create(vals)
#         except ValidationError as e:
#             request.env.cr.rollback()
#             data = {'title': _('Send info'), 'msg': e.args[0]}
#             return data
#         return True
#
#
#     @http.route(['/refrence2/product/'], type='json', auth="public", website=True)
#     def check_products_onchange(self, product, **kw):
#         response = request.env['hr.request.type'].sudo().search([('id', '=', product)])
#         return response.types