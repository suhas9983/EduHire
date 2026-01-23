from utils import create_dashboard_blueprint

admin_bp = create_dashboard_blueprint(
    name="admin",
    url_prefix="/admin",
    template_file="admin_dashboard.html",
    login_required_enabled=False
)
