from odoo import fields, models


class EmployeeChildrenLine(models.Model):
    _name = 'employee.children.line'
    _description = 'Employee Children Information'
    _rec_name = 'child_name'

    employee_id = fields.Many2one(
        'hr.employee',
        string='Employee',
        ondelete='cascade'
    )

    child_name = fields.Char(
        string='Child Name',
        required=True
    )

    child_dob = fields.Date(
        string='Child DOB'
    )

    gender = fields.Selection(
        [
            ('male', 'Male'),
            ('female', 'Female'),
            ('other', 'Other'),
        ],
        string='Gender'
    )