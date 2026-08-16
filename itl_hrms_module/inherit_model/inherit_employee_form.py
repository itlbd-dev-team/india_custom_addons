from odoo import fields, models, api, _
from odoo.exceptions import UserError
from datetime import date, timedelta



class InheritEmployeeInfo(models.Model):
    _inherit = 'hr.employee'

    # Official Information
    empl_types = fields.Selection([('probation', 'Probation'),('permanent', 'Permanent'),], string='Employee Types')
    date_of_joining = fields.Date(string='Date of joining')
    date_of_confirm = fields.Date(string='Date of confirmation')
    date_of_separation = fields.Date(string='Date of separation')
    section = fields.Selection([
        ('line_section', 'Section'),
        ('line_note', 'Note'),
    ], default=False)
    shift_name = fields.Selection([
        ('morning', 'Morning'),
        ('evening', 'Evening'),
        ('night', 'Night'),
    ], default=False)
    shift_effective_date = fields.Date(string='Shift effective date')
    employee_grade = fields.Char(string='Employee Grade')
    cost_center = fields.Char(string='Cost Center')
    head_type = fields.Selection([('direct', 'Direct'),
        ('indirect', 'Indirect'),])
    employee_category = fields.Selection([('staff', 'Staff'),
                                  ('worker', 'Worker'), ])
    functional_reporting_person = fields.Many2one(comodel_name='hr.employee',string='Functional Reporting')
    main_reporting_person = fields.Many2one(comodel_name='hr.employee',string='Main Reporting')

    # Personal Information
    employee_id = fields.Char(string='Employee ID')
    mother_name = fields.Char(string='Mother Name')
    father_name = fields.Char(string='Father Name')
    height = fields.Integer(string='Height (in cm)')
    blood_group = fields.Char(string='Blood Group')
    religion = fields.Selection(
        [
            ('islam', 'Islam'),
            ('hinduism', 'Hinduism'),
            ('christianity', 'Christianity'),
            ('buddhism', 'Buddhism'),
            ('judaism', 'Judaism'),
            ('sikhism', 'Sikhism'),
            ('jainism', 'Jainism'),
            ('bahai', "Bahá'í Faith"),
            ('zoroastrianism', 'Zoroastrianism'),
            ('other', 'Other'),
        ],
        string='Religion'
    )
    # present
    present_address = fields.Char(string='Present Address')
    present_post_office = fields.Char(string='Present Post Office')
    present_postal_code = fields.Char(string='Present Postal Code')
    present_upzilla =fields.Char(string='Present Upzilla')
    present_zilla =fields.Char(string='Present Zilla')
    present_division = fields.Char(string='Present Division')
    present_country = fields.Char(string='Present Country')
    is_same_present_permanent_address = fields.Boolean(default=False)
    #permanent
    permanent_address = fields.Char(string='Permanent Address')
    permanent_postal_code = fields.Char(string='Permanent Postal Code')
    permanent_post_office = fields.Char(string='Permanent Post Office')
    permanent_upzilla = fields.Char(string='Permanent Upzilla')
    permanent_zilla = fields.Char(string='Permanent Zilla')
    permanent_division = fields.Char(string='Permanent Division')
    permanent_country = fields.Char(string='Permanent Country')

    tin_certificate_no = fields.Char(string='Tin Certificate No')
    birth_registration_no = fields.Char(string='Birth Registration No')
    employee_signature = fields.Binary(string='Employee Signature')
    # Emergency Person Information
    bank_name = fields.Many2one(comodel_name='res.bank', string='Bank Name')
    routing_no = fields.Char(string='Routing No.')
    issuing_branch = fields.Many2one('branch.info', string="Issuing Branch", index=True)
    swift_bank_code = fields.Char(string="SWIFT Code")


    education_line_ids = fields.One2many(
        'employee.education.line',
        'employee_id',
        string='Education'
    )
    professional_certification_line_ids = fields.One2many(
        'employee.professional.certification.line',
        'employee_id',
        string='Professional Certifications'
    )
    language_proficiency_line_ids = fields.One2many(
        'employee.language.proficiency.line',
        'employee_id',
        string='Language Proficiency'
    )
    nomination_line_ids = fields.One2many(
        'employee.nomination.line',
        'employee_id',
        string='Nomination History'
    )



    children_line_ids = fields.One2many(
        'employee.children.line',
        'employee_id',
        string='Children'
    )
    reference_line_ids = fields.One2many(
        'employee.reference.line',
        'employee_id',
        string='References'
    )



    increment_history_line_ids = fields.One2many(
        'employee.increment.history.line',
        'employee_id',
        string='Increment History'
    )
    promotion_history_line_ids = fields.One2many(
        'employee.promotion.history.line',
        'employee_id',
        string='Employment or Promotion History'
    )

    training_history_line_ids = fields.One2many(
        'employee.training.history.line',
        'employee_id',
        string='Training History'
    )

    @api.onchange(
        'is_same_present_permanent_address',  # ← trigger on checkbox toggle
        'present_address',
        'present_post_office',
        'present_postal_code',
        'present_upzilla',
        'present_zilla',
        'present_division',
        'present_country',
    )
    def _onchange_present_address(self):
        if self.is_same_present_permanent_address:
            # ── Copy all present fields to permanent ──────────────────────
            self.permanent_address = self.present_address
            self.permanent_post_office = self.present_post_office
            self.permanent_postal_code = self.present_postal_code
            self.permanent_upzilla = self.present_upzilla
            self.permanent_zilla = self.present_zilla
            self.permanent_division = self.present_division
            self.permanent_country = self.present_country
        else:
            # ── Uncheck → clear permanent fields ─────────────────────────
            self.permanent_address = False
            self.permanent_post_office = False
            self.permanent_postal_code = False
            self.permanent_upzilla = False
            self.permanent_zilla = False
            self.permanent_division = False
            self.permanent_country = False














class EmployeeEducationLine(models.Model):
    _name = 'employee.education.line'
    _description = 'Employee Education'

    employee_id = fields.Many2one(
        'hr.employee',
        string='Employee',
        ondelete='cascade'
    )

    exam_name = fields.Selection([
        ('ssc', 'SSC'),
        ('hsc', 'HSC'),
        ('diploma', 'Diploma'),
        ('bsc', 'Bachelor'),
        ('msc', 'Master'),
        ('phd', 'PhD'),
    ], string='Exam Name')

    board = fields.Char(
        string='Board'
    )

    institute_name = fields.Char(
        string='Institute Name'
    )

    passing_year = fields.Char(
        string='Passing Year'
    )

    major_group = fields.Char(
        string='Major Group'
    )

    result_type = fields.Selection(
        [
            ('cgpa', 'CGPA'),
            ('gpa', 'GPA'),
            ('division', 'Division'),
            ('class', 'Class'),
            ('grade', 'Grade'),
        ],
        string='Result Type'
    )

    cgpa = fields.Float(
        string='CGPA',
        digits=(10, 2)
    )

    certificate_no = fields.Char(
        string='Certificate No'
    )








class EmployeeProfessionalCertificationLine(models.Model):
    _name = 'employee.professional.certification.line'
    _description = 'Employee Professional Certification'
    _rec_name = 'certification_name'

    employee_id = fields.Many2one(
        'hr.employee',
        string='Employee',
        ondelete='cascade'
    )

    certification_name = fields.Char(
        string='Professional Certification Name',
        required=True
    )

    institute_name = fields.Char(
        string='Professional Certification Institute Name',
        required=True
    )

    duration = fields.Char(
        string='Duration'
    )








class EmployeeLanguageProficiencyLine(models.Model):
    _name = 'employee.language.proficiency.line'
    _description = 'Employee Language Proficiency'

    employee_id = fields.Many2one(
        'hr.employee',
        string='Employee',
        ondelete='cascade'
    )

    mother_language = fields.Boolean(
        string='Mother Language'
    )

    language = fields.Selection(
        [
            ('bangla', 'Bangla'),
            ('english', 'English'),
            ('hindi', 'Hindi'),
            ('arabic', 'Arabic'),
            ('urdu', 'Urdu'),
            ('chinese', 'Chinese'),
            ('french', 'French'),
            ('german', 'German'),
            ('japanese', 'Japanese'),
            ('other', 'Other'),
        ],
        string='Language',
        required=True
    )

    writing = fields.Selection(
        [
            ('excellent', 'Excellent'),
            ('good', 'Good'),
            ('fair', 'Fair'),
            ('poor', 'Poor'),
        ],
        string='Writing'
    )

    reading = fields.Selection(
        [
            ('excellent', 'Excellent'),
            ('good', 'Good'),
            ('fair', 'Fair'),
            ('poor', 'Poor'),
        ],
        string='Reading'
    )

    speaking = fields.Selection(
        [
            ('excellent', 'Excellent'),
            ('good', 'Good'),
            ('fair', 'Fair'),
            ('poor', 'Poor'),
        ],
        string='Speaking'
    )

    listening = fields.Selection(
        [
            ('excellent', 'Excellent'),
            ('good', 'Good'),
            ('fair', 'Fair'),
            ('poor', 'Poor'),
        ],
        string='Listening'
    )