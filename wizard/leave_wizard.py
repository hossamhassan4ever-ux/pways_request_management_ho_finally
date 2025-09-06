from odoo import fields, models

class LeaveWizard(models.TransientModel):
    _name = 'leave.wizard'

    holiday_status_id = fields.Many2one('hr.leave.type', string="Time Off Type")

    def action_create_leave(self):
        hr_leave_obj = self.env['hr.leave'].search([])
        active_id = self.env.context.get('active_id')
        request_id = self.env['request.request'].browse(active_id)
        vals = {
            'employee_id' : request_id.employee_id.id,
            'holiday_status_id': self.holiday_status_id.id,
            'request_date_from': request_id.start_date,
            'request_date_to': request_id.end_date,
            'date_from': request_id.start_date,
            'date_to': request_id.end_date,
            'name': request_id.description,
            'request_id': request_id.id,
        }
        res = hr_leave_obj.create(vals)
        return res