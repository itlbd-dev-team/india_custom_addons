from odoo import fields, models, api, _
from odoo.exceptions import UserError, ValidationError
from datetime import date, timedelta


class EmployeeNominationLine(models.Model):
    _name = 'employee.nomination.line'
    _description = 'Employee Nomination History'
    _rec_name = 'nominee_name'

    employee_id = fields.Many2one(
        'hr.employee',
        string='Employee',
        ondelete='cascade'
    )

    entitlement_name = fields.Selection(
        [
            ('pf', 'PF'),
            ('gratuity', 'Gratuity'),
        ],
        string='Entitlement Name',
        required=True
    )

    nominee_name = fields.Char(
        string='Nominee Name',
        required=True
    )

    percentage_share = fields.Float(
        string='Percentage of Share'
    )

    date_of_birth = fields.Date(
        string='Date of Birth'
    )

    relation_with_nominee = fields.Selection(
        [
            ('father', 'Father'),
            ('mother', 'Mother'),
            ('spouse', 'Spouse'),
            ('brother', 'Brother'),
            ('sister', 'Sister'),
            ('son', 'Son'),
            ('daughter', 'Daughter'),
            ('relative', 'Relative'),
            ('friend', 'Friend'),
            ('guardian', 'Guardian'),
            ('other', 'Other'),
        ],
        string='Relation'
    )

    nid_no = fields.Char(
        string='NID No'
    )

    mobile_number = fields.Char(
        string='Mobile Number'
    )

    email = fields.Char(
        string='Email'
    )

    present_address = fields.Text(
        string='Present Address'
    )

    permanent_address = fields.Text(
        string='Permanent Address'
    )
    types = fields.Selection([('all','All'),('nominee', 'Nominee'), ('emergency_contact', 'Emergency Contact'), ('family','Family')], string='Types')

    @api.constrains('employee_id', 'entitlement_name', 'percentage_share')
    def _check_nominee_share(self):
        """PF and Gratuity nominee shares of one employee may not exceed 100%."""
        for employee in self.mapped('employee_id'):
            for entitlement in ('pf', 'gratuity'):
                total = sum(
                    employee.nomination_line_ids.filtered(
                        lambda r: r.entitlement_name == entitlement
                    ).mapped('percentage_share')
                )
                if total > 100:
                    raise ValidationError(
                        _("Total share for %s cannot exceed 100%%.") % entitlement.upper()
                    )
