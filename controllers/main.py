from odoo import http
from odoo.http import request, Response
import logging
import json

_logger = logging.getLogger(__name__)
_logger.info(">>> main.py cargado <<<")

class FastapiController(http.Controller):

    # Endpoint de prueba de contactos
    @http.route('/api/v1/contactos', auth='public', methods=['GET'], type='http', csrf=False)
    def get_contactos(self, **kwargs):
        # Ejemplo simple: devolver todos los contactos (res.partner)
        partners = request.env['res.partner'].sudo().search([])
        result = [
            {
                'id': partner.id,
                'name': partner.name,
                'email': partner.email
            }
            for partner in partners
        ]
        return Response(
            json.dumps({'count': len(result), 'results': result}),
            content_type='application/json'
        )

    # Endpoint de consulta de compañías
    @http.route('/api/v1/maintenance/companies', auth='public', methods=['GET'], type='http', csrf=False)
    def get_companies(self, **kwargs):
        domain = []
        company_id = request.httprequest.args.get('id')
        if company_id:
            try:
                company_id = int(company_id)
            except ValueError:
                return Response(
                    json.dumps({'error': 'Invalid id format. Must be an integer.'}),
                    status=400,
                    content_type='application/json'
                )
            domain.append(('id', '=', company_id))

        companies = request.env['res.company'].sudo().search(domain)
        result = [
            {
                'id': company.id,
                'name': company.name
            }
            for company in companies
        ]
        return Response(
            json.dumps({'count': len(result), 'results': result}),
            content_type='application/json'
        )
