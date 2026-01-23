from flask import Blueprint, render_template
# from flask_login import login_required

def create_dashboard_blueprint(name, url_prefix, template_file, login_required_enabled=False):
    """
    Dynamically create a simple dashboard blueprint.

    :param name: Blueprint name
    :param url_prefix: URL prefix
    :param template_file: Template file name
    :param login_required_enabled: Boolean, wrap with @login_required
    """
    bp = Blueprint(
        name,
        __name__,
        url_prefix=url_prefix,
        template_folder="../../frontend/templates"
    )

    def view_func():
        return render_template(template_file)

    if login_required_enabled:
        # Uncomment if you have Flask-Login
        # view_func = login_required(view_func)
        pass

    bp.add_url_rule("/dashboard", view_func=view_func)
    return bp

