from odoo import api, fields, models


class EmployeeTrainingHistoryLine(models.Model):
    _name = 'employee.training.history.line'
    _description = 'Employee Training History'
    _rec_name = 'training_topic'

    employee_id = fields.Many2one(
        'hr.employee',
        string='Employee',
        required=True,
        ondelete='cascade'
    )

    training_topic = fields.Char(
        string='Training Topic',
        required=True
    )

    training_conducted_by = fields.Char(
        string='Training Conducted By'
    )

    training_type = fields.Selection(
        [
            ('internal', 'Internal'),
            ('external', 'External'),
            ('online', 'Online'),
            ('workshop', 'Workshop'),
            ('seminar', 'Seminar'),
            ('conference', 'Conference'),
        ],
        string='Training Type'
    )

    start_date = fields.Date(
        string='Start Date'
    )

    end_date = fields.Date(
        string='End Date'
    )

    training_month = fields.Selection(
        [
            ('1', 'January'),
            ('2', 'February'),
            ('3', 'March'),
            ('4', 'April'),
            ('5', 'May'),
            ('6', 'June'),
            ('7', 'July'),
            ('8', 'August'),
            ('9', 'September'),
            ('10', 'October'),
            ('11', 'November'),
            ('12', 'December'),
        ],
        string='Training Month'
    )

    training_year = fields.Integer(
        string='Training Year'
    )

    training_hour = fields.Float(
        string='Training Hour'
    )

    training_status = fields.Selection(
        [
            ('planned', 'Planned'),
            ('ongoing', 'Ongoing'),
            ('completed', 'Completed'),
            ('cancelled', 'Cancelled'),
        ],
        string='Training Status',
        default='planned'
    )

    remarks = fields.Text(
        string='Remarks'
    )

    @api.onchange('start_date')
    def _onchange_start_date(self):
        if self.start_date:
            self.training_month = str(self.start_date.month)
            self.training_year = self.start_date.year