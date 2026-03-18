{
    'name': 'Odoo modul',
    'version': '18.0.1.0.0',
    'category': 'Sales',
    'summary': 'Тестовое задание',
    'author': 'Gudinni',
    'depends': ['sale_management', 'hr'],
    'data': [
        'views/sale_order_views.xml',
        'views/sale_order_report.xml',
    ],
    'installable': True,
    'application': False,
    'license': 'LGPL-3',
}