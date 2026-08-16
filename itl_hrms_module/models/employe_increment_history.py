from odoo import fields, models, api, _


class EmployeeIncrementHistoryLine(models.Model):
    _name = 'employee.increment.history.line'
    _description = 'Employee Increment History'
    _rec_name = 'increment_type'

    employee_id = fields.Many2one(
        'hr.employee',
        string='Employee',
        ondelete='cascade'
    )

    increment_type = fields.Selection(
        [
            ('annual', 'Annual Increment'),
            ('promotion', 'Promotion Increment'),
            ('special', 'Special Increment'),
            ('adjustment', 'Salary Adjustment'),
        ],
        string='Increment Type',
        required=True
    )

    previous_salary_rule = fields.Selection(
        [
            ('worker', 'Worker'),
            ('staff', 'Staff'),
        ],
        string='Previous Salary Rule (As per Law)',
        required=True
    )

    present_salary_rule = fields.Selection(
        [
            ('worker', 'Worker'),
            ('staff', 'Staff'),
        ],
        string='Present Salary Rule (As per Law)',
        required=True
    )

    effective_date = fields.Date(
        string='Effective Date',
        required=True
    )

    previous_gross = fields.Float(
        string='Previous Gross',
        digits=(16, 2)
    )

    present_gross = fields.Float(
        string='Present Gross',
        digits=(16, 2)
    )

    increment_amount = fields.Float(
        string='Increment Amount',
        compute='_compute_increment_amount',
        store=True
    )

    @api.depends('previous_gross', 'present_gross')
    def _compute_increment_amount(self):
        for rec in self:
            rec.increment_amount = (
                rec.present_gross - rec.previous_gross
            )