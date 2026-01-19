import os
from app import create_app, db
from app.models import User, Service, CaseStudy, BlogPost, ContactSubmission, NewsletterSubscriber

# Create Flask application
app = create_app(os.getenv('FLASK_ENV', 'development'))


@app.shell_context_processor
def make_shell_context():
    """Make database models available in Flask shell"""
    return {
        'db': db,
        'User': User,
        'Service': Service,
        'CaseStudy': CaseStudy,
        'BlogPost': BlogPost,
        'ContactSubmission': ContactSubmission,
        'NewsletterSubscriber': NewsletterSubscriber
    }


@app.cli.command()
def init_db():
    """Initialize the database"""
    db.create_all()
    print('Database initialized!')


@app.cli.command()
def create_admin():
    """Create admin user"""
    from getpass import getpass

    username = input('Enter admin username: ')
    email = input('Enter admin email: ')
    password = getpass('Enter password: ')
    confirm_password = getpass('Confirm password: ')

    if password != confirm_password:
        print('Passwords do not match!')
        return

    # Check if user already exists
    if User.query.filter_by(username=username).first():
        print(f'User {username} already exists!')
        return

    # Create admin user
    admin = User(username=username, email=email, is_admin=True)
    admin.set_password(password)

    db.session.add(admin)
    db.session.commit()

    print(f'Admin user {username} created successfully!')


@app.cli.command()
def seed_services():
    """Seed database with initial services"""
    services_data = [
        {
            'slug': 'product-design-cad',
            'title': 'Product Design & CAD Modeling',
            'subtitle': 'Transform your ideas into precise 3D models',
            'description': '<p>Our expert team delivers comprehensive CAD modeling services for product development, from initial concept to manufacturing-ready designs.</p>',
            'icon_class': 'fa-cube',
            'order': 1
        },
        {
            'slug': 'mechanical-design-fea',
            'title': 'Mechanical Design & Structural Analysis (FEA)',
            'subtitle': 'Optimize your designs with advanced finite element analysis',
            'description': '<p>Comprehensive structural analysis services to ensure your products meet safety and performance requirements.</p>',
            'icon_class': 'fa-vector-square',
            'order': 2
        },
        {
            'slug': 'automotive-simulations',
            'title': 'Automotive & Transportation Simulations',
            'subtitle': 'Advanced simulations for the automotive industry',
            'description': '<p>Specialized simulation services for automotive components and systems, from crashworthiness to NVH analysis.</p>',
            'icon_class': 'fa-car',
            'order': 3
        },
        {
            'slug': 'aerospace-uav',
            'title': 'Aerospace & UAV Engineering Support',
            'subtitle': 'Cutting-edge solutions for aerospace applications',
            'description': '<p>Expert engineering support for aerospace and UAV projects, including aerodynamic analysis and structural optimization.</p>',
            'icon_class': 'fa-plane',
            'order': 4
        },
        {
            'slug': 'manufacturing-analysis',
            'title': 'Manufacturing & Industrial Equipment Analysis',
            'subtitle': 'Optimize your manufacturing processes',
            'description': '<p>Comprehensive analysis services for manufacturing equipment and industrial machinery to improve efficiency and reliability.</p>',
            'icon_class': 'fa-industry',
            'order': 5
        },
        {
            'slug': 'cfd-simulations',
            'title': 'Computational Fluid Dynamics (CFD) Simulations',
            'subtitle': 'Advanced fluid flow analysis and optimization',
            'description': '<p>State-of-the-art CFD simulations for fluid flow, heat transfer, and multiphase flow applications.</p>',
            'icon_class': 'fa-water',
            'order': 6
        },
        {
            'slug': 'thermal-analysis',
            'title': 'Thermal & Heat Transfer Analysis',
            'subtitle': 'Thermal management solutions for complex systems',
            'description': '<p>Comprehensive thermal analysis services to optimize heat dissipation and thermal management in your products.</p>',
            'icon_class': 'fa-fire',
            'order': 7
        }
    ]

    for service_data in services_data:
        # Check if service already exists
        existing = Service.query.filter_by(slug=service_data['slug']).first()
        if not existing:
            service = Service(**service_data)
            db.session.add(service)

    db.session.commit()
    print('Services seeded successfully!')


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
