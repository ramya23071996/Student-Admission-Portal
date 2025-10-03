from flask import Flask, render_template, redirect, url_for, flash, request, session
from config import Config
from models import db, StudentApplication, AdminUser
from forms import RegistrationForm, AdminLoginForm
from utils import send_email, send_sms
from flask_mail import Mail

app = Flask(__name__)
app.config.from_object(Config)

db.init_app(app)
mail = Mail(app)

with app.app_context():
    db.create_all()
    # Create default admin user if not exist
    if not AdminUser.query.filter_by(username='admin').first():
        admin = AdminUser(username='admin')
        admin.set_password('admin123')
        db.session.add(admin)
        db.session.commit()

@app.route('/')
def home():
    return redirect(url_for('register'))

@app.route('/register', methods=['GET', 'POST'])
def register():
    form = RegistrationForm()
    if form.validate_on_submit():
        existing = StudentApplication.query.filter_by(email=form.email.data).first()
        if existing:
            flash('Email already registered', 'danger')
            return redirect(url_for('register'))

        application = StudentApplication(
            fullname=form.fullname.data,
            email=form.email.data,
            phone=form.phone.data,
            address=form.address.data,
            course=form.course.data,
            status='pending',
        )
        db.session.add(application)
        db.session.commit()

        # Notify applicant
        send_email("Registration Received", form.email.data, "email_notification.html", name=form.fullname.data, status="Pending")
        send_sms(form.phone.data, "Your registration is received and pending admin approval.")

        flash('Registration successful! You will receive notification after approval.', 'success')
        return redirect(url_for('register'))
    return render_template('register.html', form=form)

@app.route('/admin/login', methods=['GET', 'POST'])
def admin_login():
    form = AdminLoginForm()
    if form.validate_on_submit():
        admin = AdminUser.query.filter_by(username=form.username.data).first()
        if admin and admin.check_password(form.password.data):
            session['admin_logged_in'] = True
            return redirect(url_for('admin_dashboard'))
        else:
            flash('Invalid credentials', 'danger')
    return render_template('login.html', form=form)

@app.route('/admin/logout')
def admin_logout():
    session.pop('admin_logged_in', None)
    return redirect(url_for('admin_login'))

@app.route('/admin/dashboard')
def admin_dashboard():
    if not session.get('admin_logged_in'):
        return redirect(url_for('admin_login'))
    applications = StudentApplication.query.order_by(StudentApplication.applied_on.desc()).all()
    return render_template('admin_dashboard.html', applications=applications)

@app.route('/admin/approve/<int:app_id>')
def approve_application(app_id):
    if not session.get('admin_logged_in'):
        return redirect(url_for('admin_login'))
    application = StudentApplication.query.get_or_404(app_id)
    application.status = 'approved'
    db.session.commit()
    send_email("Registration Approved", application.email, "email_notification.html", name=application.fullname, status="Approved")
    send_sms(application.phone, "Your registration has been approved. Welcome!")
    flash(f"Application {application.fullname} approved.", 'success')
    return redirect(url_for('admin_dashboard'))

@app.route('/admin/reject/<int:app_id>')
def reject_application(app_id):
    if not session.get('admin_logged_in'):
        return redirect(url_for('admin_login'))
    application = StudentApplication.query.get_or_404(app_id)
    application.status = 'rejected'
    db.session.commit()
    send_email("Registration Rejected", application.email, "email_notification.html", name=application.fullname, status="Rejected")
    send_sms(application.phone, "Your registration has been rejected. Contact admin for details.")
    flash(f"Application {application.fullname} rejected.", 'warning')
    return redirect(url_for('admin_dashboard'))

if __name__ == '__main__':
    app.run(debug=True)
