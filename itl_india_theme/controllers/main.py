# -*- coding: utf-8 -*-
import base64
import logging

from odoo.http import Controller, request, route
from odoo.tools.mimetypes import guess_mimetype

_logger = logging.getLogger(__name__)


class ItlIndiaLoginBackground(Controller):

    @route('/itl_india_theme/login_background', type='http', auth='public', sitemap=False)
    def login_background(self, **kw):
        """Serve the company login background image.

        Never raises: when the company has no image, or the attachment is
        missing from the filestore after a database restore, a 404 is
        returned and the login page keeps its CSS gradient.
        """
        try:
            data = request.env.company.sudo().itl_login_background
            if not data:
                return request.not_found()
            image = base64.b64decode(data)
        except Exception:
            _logger.warning("ITL login background could not be loaded", exc_info=True)
            return request.not_found()

        return request.make_response(image, [
            ('Content-Type', guess_mimetype(image, default='image/png')),
            ('Content-Length', str(len(image))),
            ('Cache-Control', 'public, max-age=3600'),
        ])
