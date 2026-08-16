from odoo import fields, models


class EmployeeReferenceLine(models.Model):
    _name = 'employee.reference.line'
    _description = 'Employee Reference Information'
    _rec_name = 'reference_name'

    employee_id = fields.Many2one(
        'hr.employee',
        string='Employee',
        ondelete='cascade'
    )

    reference_name = fields.Char(
        string='Reference Name',
        required=True
    )

    reference_organization = fields.Char(
        string='Reference Organization'
    )

    designation = fields.Char(
        string='Designation'
    )

    reference_contact_no = fields.Char(
        string='Reference Contact No'
    )

    reference_email = fields.Char(
        string='Reference Email'
    )

    reference_relation = fields.Char(
        string='Reference Relation'
    )
