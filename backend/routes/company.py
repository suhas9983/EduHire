from utils import create_dashboard_blueprint

company_bp = create_dashboard_blueprint(
    name="company",
    url_prefix="/company",
    template_file="company_dashboard.html",
    login_required_enabled=False
)
