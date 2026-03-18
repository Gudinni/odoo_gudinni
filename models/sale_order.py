import string
import random
from odoo import models, fields, api
from odoo.exceptions import ValidationError

class SaleOrder(models.Model):
    _inherit = 'sale.order'

    def _default_new_field(self):
        return ''.join(random.choices(string.ascii_letters, k=10))

    issuer_id = fields.Many2one(
        comodel_name='hr.employee',
        string='Ответственный за выдачу товара',
        required=True,
    )

    new_field = fields.Char(
        string='New Field',
        default=_default_new_field,
    )

    @api.constrains('new_field')
    def _check_new_field_length(self):
        for order in self:
            if order.new_field and len(order.new_field) > 30:
                raise ValidationError("Длина текста должна быть меньше 30 символов!")

    @api.onchange('order_line', 'date_order')
    def _onchange_update_new_field(self):
        for order in self:
            if order.state == 'draft':
                date_str = order.date_order.strftime('%d/%m/%Y %H:%M:%S') if order.date_order else ''
                total = order.amount_total
                order.new_field = f"{date_str} + {total:.2f}"