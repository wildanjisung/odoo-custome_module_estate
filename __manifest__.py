# file: /home/$USER/src/tutorials/estate/__manifest__.py

{
    'name': 'Estate Management',
    'version': '1.0',
    'category': 'Real Estate',
    'summary': 'Basic estate management module',
    'description': 'A tutorial module to manage estates.',
    'author': 'Will',
    'depends': ['base'],  # Only base module is required for now
    'data': [
        'security/ir.model.access.csv',
        'views/estate_property_views.xml',
        'views/estate_menus.xml',             # menus last
        'views/estate_property_type_views.xml',
        'views/estate_property_tag_views.xml',
        'views/estate_property_offer_views.xml',
    ],         # No data files yet
    'installable': True,
    'application': True,  # This makes it appear in the 'Apps' filter
}
