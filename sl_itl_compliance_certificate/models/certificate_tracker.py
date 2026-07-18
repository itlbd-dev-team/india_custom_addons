from odoo import fields, models, api, _
from odoo.exceptions import UserError
from datetime import date, timedelta
import logging

_logger = logging.getLogger(__name__)


class ItlCertificationsInfo(models.Model):
    _name = 'itl.certificate.info'
    _description = 'ITLBD Certificate Tracker'
    _rec_name = 'name'
    _inherit = ['mail.thread', 'mail.activity.mixin']


    # name = fields.Char(string="ID")
    name = fields.Char(string="Audit/Certification/Document Name")
    audit_standard = fields.Char(string="Audit/Certification/License Standard")
    audit_types = fields.Selection([
        ('new_certification', 'New Certification/License'),
        ('surveillance_1', 'Surveillance Audit 1'),
        ('surveillance_2', 'Surveillance Audit 2'),
        ('re_certification', 'Re-Certification Audit'),
        ('renewal', 'Renewal Audit'),
        ('renewal_license', 'Renewal License'),
        ('year_audit', 'Yearly Audit'),
        ('certificate', 'Certificate'),
        ('agreement', 'Agreement'),
        ('policy', 'Policy'),
        ('mou', 'MOU'),
        ('membership', 'Membership'),
        ('license', 'License'),
        ], string="Audit/Certification/License Type",)

    certificate_no = fields.Char(string="Certificate No")
    license_no = fields.Char(string="License No")
    certificate_body = fields.Char(string="Certification/Licensing Body:")
    certificate_valid_date = fields.Date(string="Certificate/License Valid/Due/Expired Date")
    #
    certificate_last_audit_date = fields.Date(string="Last Audit/Certificate/License Received Date:")
    certificate_next_audit_date = fields.Date(string="Next Audit/Certificate/License Plan Date:")
    frequency = fields.Selection([
        ('continuing', 'Continuing'),
        ('monthly', 'Monthly'),
        ('quarterly', 'Quarterly'),
        ('6_month', '6 Months'),
        ('12_month', '12 Months'),
        ('24_month', '24 Months'),
        ('36_month', '36 Months')
    ], string="Frequency:", )

    responsible_user = fields.Many2many(
        comodel_name='res.partner',
        relation='certificate_responsible_user_rel',
        column1='certificate_id',
        column2='partner_id',
        string="Responsible:"
    )

    functional_team_member = fields.Many2many(
        comodel_name='res.partner',
        relation='certificate_functional_team_member_rel',
        column1='certificate_id',
        column2='partner_id',
        string="Functional Team Member:"
    )

    cte_status = fields.Selection([
        ('on_track', 'On Track'),
        ('complete', 'Complete'),
        ('delay', 'Delay'),
        ('future', 'Future')], string="Status", default='on_track')

    attachment_ids = fields.Many2many(
        comodel_name='ir.attachment',
        string='Upload Files',
    )

    day_remaining = fields.Integer(
        string="Day Remaining",
        compute="_compute_day_remaining",
        store=True,
        tracking=True
    )
    due_days = fields.Integer(
        string="Project Lead Time",
        help="Shows Due Days for status update.",
        compute="_compute_due_days",
        store=True,
    )
    reminder_days_input = fields.Integer(
        string="Project Lead Time",
        help="Shows Due Days for status update.",
    )
    next_reminder_date = fields.Date(
        string="Next Reminder Date",
        compute="_compute_next_reminder_date",
        store=True
    )

    cft_budget = fields.Float(string="Budget")
    actual_expense = fields.Float(string="Actual Expense")
    remaining_bal = fields.Float(string="Remaining Balance", compute='_compute_remaining_balance', store=True)

    remarks = fields.Text(string="Remarks")
    # unnecessary fields....
    certificate_valid_due_date = fields.Date(string="Certificate Due date")
    description_of_documents = fields.Text(string="Description of the Documents")
    reminder_days = fields.Many2one(
        comodel_name='reminder.conf',
        string="Reminder Days"
    )
    date_tracker_line_id = fields.One2many(
        comodel_name='license.issue.date', inverse_name='license_tracker_id', string='Date Tracker Line'
    )
    license_renew_pay_line_id = fields.One2many(comodel_name='increment.trackers', inverse_name='increment_id', string='Renew Pay Lines')
    issue_renew_date = fields.Date(string="Issue/ Renew")
    expiration_date = fields.Date(string="Expiration Date")
    due_days_create_on = fields.Date(string="Due Days Create Date")
    day_overdue = fields.Integer(string="Overdue Days", compute="_compute_day_remaining", store=True)
    # Routing info
    # Show progress bar
    routing_progress = fields.Integer(
        string="Progress (%)",
        compute="_compute_routing_progress",
        store=True
    )

    @api.depends('routing_stage')
    def _compute_routing_progress(self):
        """Compute completion % based on routing stage."""
        stage_progress_map = {
            'step1': 14,
            'step2': 28,
            'step3': 42,
            'step4': 56,
            'step5': 70,
            'step6': 84,
            'step7': 100,
        }
        for rec in self:
            rec.routing_progress = stage_progress_map.get(rec.routing_stage, 0)

    stage_step1 = fields.Boolean("Step 1 Completed")
    stage_step2 = fields.Boolean("Step 2 Completed")
    stage_step3 = fields.Boolean("Step 3 Completed")
    stage_step4 = fields.Boolean("Step 4 Completed")
    stage_step5 = fields.Boolean("Step 5 Completed")
    stage_step6 = fields.Boolean("Step 6 Completed")
    stage_step7 = fields.Boolean("Step 7 Completed")

    routing_stage = fields.Selection([
    ('step1', '1. Communication & Quotation Received'),
    ('step2', '2. Budget Approval'),
    ('step3', '3. Application/Document Submission'),
    ('step4', '4. Testing Process'),
    ('step5', '5. Auditing Process'),
    ('step6', '6. CAR'),
    ('step7', '7. Renewed'),
], default='step1', string="Routing Stage", tracking=True)

    @api.onchange('routing_stage')
    def _onchange_routing_stage(self):
        """Automatically mark all previous steps as completed."""
        stage_list = ['step1', 'step2', 'step3', 'step4', 'step5', 'step6', 'step7']

        for rec in self:
            current_index = stage_list.index(rec.routing_stage)

            # Reset all booleans
            for i in range(len(stage_list)):
                setattr(rec, f"stage_{stage_list[i]}", False)

            # Mark all steps up to current as completed
            for i in range(current_index + 1):
                setattr(rec, f"stage_{stage_list[i]}", True)

    @api.depends('certificate_valid_date', 'certificate_next_audit_date')
    def _compute_due_days(self):
        """Compute absolute days difference between two dates."""
        for rec in self:
            if rec.certificate_valid_date and rec.certificate_next_audit_date:
                delta = (rec.certificate_valid_date - rec.certificate_next_audit_date).days
                rec.due_days = delta  # always positive value
            else:
                rec.due_days = 0



    @api.depends('cft_budget', 'actual_expense')
    def _compute_remaining_balance(self):
        """ To calculate the Remaining balance of Certificate """
        for record in self:
            record.remaining_bal = record.cft_budget - record.actual_expense

    def send_certificate_expiry_reminder_email(self):
        """Send certificate expiry reminder email to all responsible users and functional team members."""
        try:
            template = self.env.ref('sl_itl_compliance_certificate.template_certificate_expiry_reminder')
        except ValueError:
            raise UserError(_("Mail template 'template_certificate_expiry_reminder' not found. Please check the XML ID."))

        for rec in self:
            # Combine responsible_user and functional_team_member
            partner_list = (rec.responsible_user | rec.functional_team_member).filtered(lambda p: p.email)

            if not partner_list:
                _logger.warning("No recipients with email found for certificate %s", rec.id)
                continue

            # Create comma-separated email list
            email_to_list = ",".join(partner_list.mapped('email'))

            # Prepare values for sending
            email_values = {
                'email_to': email_to_list,
                # 'recipient_ids': [(6, 0, partner_list.ids)],
            }

            # Send email via template
            template.send_mail(rec.id, email_values=email_values, force_send=True)
            _logger.info("Certificate expiry reminder sent for certificate %s to: %s", rec.id, email_to_list)

    def cron_send_expiry_reminders(self):
        """Send reminder emails and auto-set next reminder date."""

        today = date.today()

        records = self.search([
            ('next_reminder_date', '<=', today),
            ('cte_status', '!=', 'complete'),
            ('reminder_days', '!=', False),
        ])

        if not records:
            _logger.info("No reminders to process on %s", today)
            return

        for rec in records:
            try:
                # 1️⃣ Send email
                rec.send_certificate_expiry_reminder_email()

                # 2️⃣ Read reminder interval
                interval_days = rec.reminder_days.reminder_days

                if interval_days <= 0:
                    _logger.warning(
                        "Invalid reminder days for certificate: %s", rec.name
                    )
                    continue

                # 3️⃣ Set next reminder date
                rec.next_reminder_date = today + timedelta(days=interval_days)

                _logger.info(
                    "Reminder sent for %s | Next reminder on %s",
                    rec.name, rec.next_reminder_date
                )

            except Exception as e:
                _logger.error(
                    "Reminder failed for %s: %s",
                    rec.name, str(e)
                )

    # def cron_send_expiry_reminders(self):
    #     """Cron job: Sends certificate expiry reminders on scheduled dates."""
    #     today = date.today()
    #
    #     # Search for certificates with reminder today or earlier (to catch missed reminders)
    #     records = self.search([
    #         ('next_reminder_date', '<=', today),
    #         ('cte_status', '!=', 'complete')
    #     ])
    #
    #     if not records:
    #         _logger.info("No certificate reminders to send for today: %s", today)
    #         return
    #
    #     for rec in records:
    #         try:
    #             # Send the reminder email
    #             rec.send_certificate_expiry_reminder_email()
    #
    #             # Schedule next reminder 7 days later
    #             rec.next_reminder_date = today + timedelta(days=7)
    #
    #             _logger.info(
    #                 "Reminder sent for certificate ID %s (%s). Next reminder scheduled on %s.",
    #                 rec.id, rec.name, rec.next_reminder_date
    #             )
    #
    #         except Exception as e:
    #             _logger.error(
    #                 "Failed to send certificate expiry reminder for certificate ID %s (%s): %s",
    #                 rec.id, rec.name, str(e)
    #             )

    @api.depends('certificate_next_audit_date', 'cte_status')
    def _compute_next_reminder_date(self):
        """Always recompute next reminder date based on next audit date."""
        for rec in self:
            if not rec.certificate_next_audit_date or rec.cte_status == 'complete':
                rec.next_reminder_date = False
            else:
                rec.next_reminder_date = rec.certificate_next_audit_date + timedelta(days=7)


    @api.depends('due_days', 'certificate_next_audit_date', 'cte_status')
    def _compute_day_remaining(self):
        """Decrease remaining days daily & allow overdue (negative values).
           Stops decreasing when status is complete.
        """
        today = date.today()

        for rec in self:

            # If completed → freeze remaining days
            if rec.cte_status == 'complete':
                rec.day_remaining = rec.due_days
                rec.day_overdue = 0
                continue

            if rec.due_days and rec.certificate_next_audit_date:

                #  Days passed after plan date
                passed_days = (today - rec.certificate_next_audit_date).days

                # Remaining days (can go negative → overdue)
                remaining = rec.due_days - passed_days

                rec.day_remaining = remaining

                # Overdue only when negative
                rec.day_overdue = abs(remaining) if remaining < 0 else 0

            else:
                rec.day_remaining = rec.due_days or 0
                rec.day_overdue = 0

    def cron_update_day_remaining(self):
        """Cron executes daily to recompute remaining days."""
        records = self.search([])  # Update all certificates
        records._compute_day_remaining()







class LicenseCertificationsInfo(models.Model):
    _name = 'license.issue.date'
    _description = 'ITLBD Certificate/License Tracker Issues Date'

    issue_date = fields.Date(string='Issue Date')
    renew_date = fields.Date(string='Renew Date')
    license_tracker_id = fields.Many2one(comodel_name='itl.certificate.info', string='License/Certificate Tracker')

class PaymentIncrementTracker(models.Model):
    _name = 'increment.trackers'
    _description = 'ITLBD Certificate/License Payment Increment Tracker'

    increment = fields.Float(string='Payment Increment')
    percentage = fields.Float(string='Percent(%)')
    year = fields.Many2one(comodel_name='year.conf' ,string='Year')
    increment_id = fields.Many2one(comodel_name='itl.certificate.info', string='License/Certificate Tracker')