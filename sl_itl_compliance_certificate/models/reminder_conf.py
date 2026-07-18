from odoo import fields, models, api, _
from odoo.exceptions import UserError
from datetime import date, timedelta
import logging

_logger = logging.getLogger(__name__)


class NotificationReminderConf(models.Model):
    _name = 'reminder.conf'
    _description = 'Certificate Reminder'
    _rec_name = 'name'

    name = fields.Char(
        string='Reminder Name',
        required=True,
        compute='_compute_set_name',
        store=True,
    )

    reminder_days = fields.Integer(
        string='Reminder Interval (Days)',
        required=True,
        help="Number of days between reminders"
    )

    created_by = fields.Many2one(
        comodel_name='res.users',
        string='Created By',
        default=lambda self: self.env.user,
        readonly=True
    )

    @api.depends('reminder_days', 'created_by')
    def _compute_set_name(self):
        for rec in self:
            if rec.reminder_days and rec.created_by:
                rec.name = f"Every-{rec.reminder_days} Days"
            elif rec.reminder_days:
                rec.name = f"{rec.reminder_days} Days"

    @api.model
    def create(self, vals):
        reminder_days = vals.get('reminder_days')
        user = self.env['res.users'].browse(vals.get('created_by')) if vals.get('created_by') else self.env.user

        if reminder_days:
            vals['name'] = f"{reminder_days} Days - {user.name}"

        return super().create(vals)

    def write(self, vals):
        for rec in self:
            reminder_days = vals.get('reminder_days', rec.reminder_days)
            user = rec.created_by or self.env.user
            vals['name'] = f"{reminder_days} Days - {user.name}"
        return super().write(vals)
