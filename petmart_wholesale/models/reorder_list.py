from odoo import fields, models

MAX_LISTS = 20
MAX_LINES = 200


class PetmartReorderList(models.Model):
    """A customer's saved product list on the Reorder page (/reorder), e.g. "Monthly dog food".
    Shared by everyone at the same business (commercial partner). Managed by the customers
    on the website; staff can look at them in the backend."""
    _name = 'petmart.reorder.list'
    _description = 'Saved product list (Reorder)'
    _order = 'write_date desc, id desc'

    name = fields.Char(required=True)
    partner_id = fields.Many2one('res.partner', "Customer", required=True, index=True, ondelete='cascade')
    line_ids = fields.One2many('petmart.reorder.list.line', 'list_id', "Products")
    product_count = fields.Integer(compute='_compute_product_count')

    def _compute_product_count(self):
        for product_list in self:
            product_list.product_count = len(product_list.line_ids)

    def _set_products(self, quantities):
        """Add products or update their quantity. quantities: {product_id: qty}"""
        self.ensure_one()
        existing = {line.product_id.id: line for line in self.line_ids}
        new_lines = []
        for product_id, qty in quantities.items():
            if product_id in existing:
                existing[product_id].quantity = qty
            elif len(existing) + len(new_lines) < MAX_LINES:
                new_lines.append({'list_id': self.id, 'product_id': product_id, 'quantity': qty})
        if new_lines:
            self.env['petmart.reorder.list.line'].create(new_lines)
        self.write({'name': self.name})  # bump write_date: most recently used list first


class PetmartReorderListLine(models.Model):
    _name = 'petmart.reorder.list.line'
    _description = 'Saved product list line'
    _order = 'id'

    list_id = fields.Many2one('petmart.reorder.list', required=True, index=True, ondelete='cascade')
    product_id = fields.Many2one('product.product', required=True, ondelete='cascade')
    quantity = fields.Integer(default=1)
