from odoo import models, fields, api,  _
from odoo.exceptions import ValidationError
import base64

class BankApplication(models.Model):
    _name = 'bank.application'
    _description = 'Bank Application '

    name = fields.Char("Full Name", required=True)
    pan_number = fields.Char("PAN Number", required=True)
    aadhaar_number = fields.Char("Aadhaar Number", required=True)
    email = fields.Char("Email", required=True)
    mobile = fields.Char("Mobile Number", required=True)

  

    video_kyc_status = fields.Selection([('pending', 'Pending'), ('done', 'Completed')], default='pending')
    deposit_type = fields.Selection([('fixed', 'Fixed Deposit'), ('recurring', 'Recurring Deposit')])
    account_operation = fields.Selection([('single', 'Single'), ('joint', 'Joint')])
    agreement_signed = fields.Boolean("Agreement Accepted", default=False)
    nominee_name = fields.Char("Nominee Name")
    nominee_relation = fields.Char("Nominee Relation")
    terms_accepted = fields.Boolean("Terms and Conditions", required=True)
    id_proof_photo = fields.Binary("ID Proof Upload")
    live_photo = fields.Binary("Live Photo")
    e_sign = fields.Boolean("E-Signed", default=False)
    initial_fund_amount = fields.Float("Initial Funding Amount")



    @api.constrains('pan_number')
    def _check_pan_number(self):
        for rec in self:
            if rec.pan_number and len(rec.pan_number) != 10:
                raise ValidationError("Invalid PAN Number.")

    @api.constrains('aadhaar_number')
    def _check_aadhaar_number(self):
        for rec in self:
            if rec.aadhaar_number and len(rec.aadhaar_number) != 12:
                raise ValidationError("Invalid Aadhaar Number.")

    # live_photo = fields.Binary("Live Photo")
    # live_photo_filename = fields.Char("Live Photo Filename")

    # @api.model
    # def save_live_photo(self, res_id, data_url):
    #     record = self.browse(res_id)
    #     header, encoded = data_url.split(",", 1)
    #     record.write({
    #         'live_photo': base64.b64decode(encoded),
    #         'live_photo_filename': 'live_photo.png',
    #     })
    #     return True

    # @api.model
    # def save_live_photo(self, res_id, data_url):
    #     record = self.browse(res_id)
    #     if not record.exists():
    #         return False
    #     header, encoded = data_url.split(",", 1)
    #     record.write({
    #         'live_photo': base64.b64decode(encoded),
    #         'live_photo_filename': 'live_photo.png',
    #     })
    #     return True

    def capture_live_photo(self):
    # dummy method to avoid "no function" error
    # actual behavior handled in JS
        pass
