from odoo import fields, models


class EmployeePromotionHistoryLine(models.Model):
    _name = 'employee.promotion.history.line'
    _description = 'Employee Employment/Promotion History'
    _rec_name = 'promotion_type'

    employee_id = fields.Many2one(
        'hr.employee',
        string='Employee',
        ondelete='cascade'
    )

    promotion_type = fields.Selection(
        [
            ('appointment', 'Appointment'),
            ('promotion', 'Promotion'),
            ('demotion', 'Demotion'),
            ('transfer', 'Transfer'),
            ('department_change', 'Department Change'),
            ('designation_change', 'Designation Change'),
        ],
        string='Promotion Type',
        required=True
    )

    effective_date = fields.Date(
        string='Effective Date',
        required=True
    )

    pre_designation_id = fields.Many2one(
        'hr.job',
        string='Pre Designation'
    )

    post_designation_id = fields.Many2one(
        'hr.job',
        string='Post Designation'
    )

    pre_department_id = fields.Many2one(
        'hr.department',
        string='Pre Department'
    )

    post_department_id = fields.Many2one(
        'hr.department',
        string='Post Department'
    )