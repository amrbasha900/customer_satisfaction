import frappe

def after_install():
    from . import utils
    # Ensure custom field exists after app installation
    utils.create_custom_field()


