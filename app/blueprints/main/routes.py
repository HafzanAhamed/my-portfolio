import re
import time
from functools import wraps
from hmac import compare_digest

from flask import abort, current_app, flash, redirect, render_template, request, session, url_for

from ...extensions import db
from ...mail import MailConfigurationError, send_contact_email
from ...models import ContactSubmission, Project
from ...seed import PROFILE, PROJECT_DETAILS
from . import main_bp


EMAIL_PATTERN = re.compile(r'^[^@\s]+@[^@\s]+\.[A-Za-z0-9-]{2,}$')


def validate_csrf_token():
    submitted_token = request.form.get('csrf_token', '')
    return bool(submitted_token) and compare_digest(submitted_token, session.get('csrf_token', ''))


def admin_required(view):
    @wraps(view)
    def wrapped_view(*args, **kwargs):
        if not session.get('is_admin_authenticated'):
            flash('Please log in to access the admin dashboard.', 'warning')
            return redirect(url_for('main.admin_login', next=request.path))
        return view(*args, **kwargs)

    return wrapped_view


def build_project_context(project):
    matching_profile_project = next(
        (item for item in PROFILE.get('project_experience', []) if item['title'] == project.title),
        None,
    )
    return matching_profile_project, PROJECT_DETAILS.get(project.title, {})


def normalize_next_url(next_url):
    if next_url and next_url.startswith('/'):
        return next_url
    return url_for('main.admin_dashboard')


def validate_contact_form(name, email, subject, message, company, website):
    errors = []

    if website.strip():
        return ['spam-detected']

    if not name or len(name.strip()) < 2:
        errors.append('Please enter your name.')
    elif len(name.strip()) > 120:
        errors.append('Name must be 120 characters or fewer.')

    if not email or not EMAIL_PATTERN.match(email.strip()):
        errors.append('Please enter a valid email address.')

    if not subject or len(subject.strip()) < 3:
        errors.append('Please enter a subject with at least 3 characters.')
    elif len(subject.strip()) > 120:
        errors.append('Subject must be 120 characters or fewer.')

    if company and len(company.strip()) > 120:
        errors.append('Company must be 120 characters or fewer.')

    if not message or len(message.strip()) < 30:
        errors.append('Please enter a message with at least 30 characters.')
    elif len(message.strip()) > 2000:
        errors.append('Message must be 2000 characters or fewer.')

    last_submission = session.get('last_contact_submission_at')
    cooldown_seconds = current_app.config.get('CONTACT_RATE_LIMIT_SECONDS', 30)
    now = time.time()
    if last_submission and now - last_submission < cooldown_seconds:
        wait_seconds = int(cooldown_seconds - (now - last_submission)) + 1
        errors.append(f'Please wait {wait_seconds} seconds before sending another message.')

    return errors


def build_contact_form_data():
    return {
        'name': request.form.get('name', '').strip(),
        'email': request.form.get('email', '').strip(),
        'subject': request.form.get('subject', '').strip(),
        'company': request.form.get('company', '').strip(),
        'message': request.form.get('message', '').strip(),
        'website': request.form.get('website', '').strip(),
    }


def build_submission_message(form_data):
    message_lines = [
        f"Subject: {form_data['subject']}",
        f"Company: {form_data['company'] or 'Not provided'}",
        '',
        form_data['message'],
    ]
    return '\n'.join(message_lines)


def normalize_optional_url(value):
    value = value.strip()
    if not value:
        return None
    return value


def build_project_form_data(project=None):
    return {
        'title': project.title if project else '',
        'short_description': project.short_description if project else '',
        'long_description': project.long_description if project else '',
        'tech_stack': project.tech_stack if project else '',
        'github_url': project.github_url or '' if project else '',
        'live_url': project.live_url or '' if project else '',
        'project_type': project.project_type if project else '',
        'sort_order': str(project.sort_order) if project else '0',
        'featured': project.featured if project else True,
    }


def parse_project_form():
    form_data = {
        'title': request.form.get('title', '').strip(),
        'short_description': request.form.get('short_description', '').strip(),
        'long_description': request.form.get('long_description', '').strip(),
        'tech_stack': request.form.get('tech_stack', '').strip(),
        'github_url': request.form.get('github_url', '').strip(),
        'live_url': request.form.get('live_url', '').strip(),
        'project_type': request.form.get('project_type', '').strip(),
        'sort_order': request.form.get('sort_order', '0').strip(),
        'featured': request.form.get('featured') == 'on',
    }

    errors = []

    if not form_data['title']:
        errors.append('Title is required.')
    if not form_data['short_description']:
        errors.append('Short description is required.')
    if not form_data['long_description']:
        errors.append('Long description is required.')
    if not form_data['tech_stack']:
        errors.append('Tech stack is required.')
    if not form_data['project_type']:
        errors.append('Project type is required.')

    for field_name in ('github_url', 'live_url'):
        value = form_data[field_name]
        if value and not value.startswith(('http://', 'https://')):
            errors.append(f'{field_name.replace("_", " ").title()} must start with http:// or https://.')

    try:
        form_data['sort_order'] = int(form_data['sort_order'] or '0')
    except ValueError:
        errors.append('Sort order must be a number.')

    return form_data, errors


@main_bp.route('/')
def home():
    featured_projects = (
        Project.query.filter_by(featured=True)
        .order_by(Project.sort_order.asc(), Project.title.asc())
        .limit(4)
        .all()
    )
    return render_template('index.html', featured_projects=featured_projects, profile=PROFILE)


@main_bp.route('/about')
def about():
    return render_template('about.html', profile=PROFILE)


@main_bp.route('/resume')
def resume():
    project_list = Project.query.order_by(Project.sort_order.asc(), Project.title.asc()).all()
    return render_template('resume.html', profile=PROFILE, projects=project_list)


@main_bp.route('/skills')
def skills():
    return render_template('skills.html', profile=PROFILE)


@main_bp.route('/projects')
def projects():
    project_list = Project.query.order_by(Project.sort_order.asc(), Project.title.asc()).all()
    return render_template('projects.html', projects=project_list, profile=PROFILE)


@main_bp.route('/projects/<int:project_id>')
def project_detail(project_id):
    project = db.session.get(Project, project_id)
    if project is None:
        abort(404)

    project_context, project_meta = build_project_context(project)
    related_projects = (
        Project.query.filter(Project.id != project.id)
        .order_by(Project.sort_order.asc(), Project.title.asc())
        .limit(3)
        .all()
    )
    return render_template(
        'project_detail.html',
        project=project,
        project_context=project_context,
        project_meta=project_meta,
        related_projects=related_projects,
        profile=PROFILE,
    )


@main_bp.route('/contact', methods=['GET', 'POST'])
def contact():
    form_data = {
        'name': '',
        'email': '',
        'subject': '',
        'company': '',
        'message': '',
        'website': '',
    }

    if request.method == 'POST':
        form_data = build_contact_form_data()

        if not validate_csrf_token():
            flash('Your session expired. Please refresh the page and try again.', 'danger')
            return render_template('contact.html', profile=PROFILE, form_data=form_data), 400

        errors = validate_contact_form(**form_data)

        if errors == ['spam-detected']:
            current_app.logger.warning('Spam form submission blocked by honeypot field.')
            flash('Your message was sent successfully. I will get back to you soon.', 'success')
            return redirect(url_for('main.contact'))

        if errors:
            for error in errors:
                flash(error, 'danger')
            return render_template('contact.html', profile=PROFILE, form_data=form_data), 400

        submission = ContactSubmission(
            name=form_data['name'],
            email=form_data['email'],
            message=build_submission_message(form_data),
        )
        db.session.add(submission)
        db.session.commit()
        session['last_contact_submission_at'] = time.time()

        current_app.logger.info(
            'New contact submission from %s <%s> with subject %s',
            submission.name,
            submission.email,
            form_data['subject'],
        )

        try:
            send_contact_email(current_app, submission)
            flash('Your message was sent successfully. I will get back to you soon.', 'success')
        except MailConfigurationError as error:
            current_app.logger.warning('SMTP not configured: %s', error)
            flash(
                'Your message was saved, but email sending is not configured yet. Set the Gmail SMTP environment variables to enable delivery.',
                'warning',
            )
        except Exception:
            current_app.logger.exception('Failed to send contact email for submission %s', submission.id)
            flash(
                'Your message was saved, but email delivery failed. Please check the server SMTP settings.',
                'warning',
            )

        return redirect(url_for('main.contact'))

    return render_template('contact.html', profile=PROFILE, form_data=form_data)


@main_bp.route('/admin/login', methods=['GET', 'POST'])
def admin_login():
    if session.get('is_admin_authenticated'):
        return redirect(url_for('main.admin_dashboard'))

    if request.method == 'POST':
        if not validate_csrf_token():
            flash('Your session expired. Please refresh the page and try again.', 'danger')
            return render_template('admin_login.html'), 400

        username = request.form.get('username', '').strip()
        password = request.form.get('password', '')

        if compare_digest(username, current_app.config['ADMIN_USERNAME']) and compare_digest(
            password,
            current_app.config['ADMIN_PASSWORD'],
        ):
            session['is_admin_authenticated'] = True
            flash('Admin access granted.', 'success')
            return redirect(normalize_next_url(request.args.get('next')))

        flash('Invalid admin credentials.', 'danger')

    return render_template('admin_login.html')


@main_bp.route('/admin/logout', methods=['POST'])
@admin_required
def admin_logout():
    if not validate_csrf_token():
        flash('Your session expired. Please refresh the page and try again.', 'danger')
        return redirect(url_for('main.admin_dashboard'))

    session.pop('is_admin_authenticated', None)
    flash('Admin session closed.', 'success')
    return redirect(url_for('main.admin_login'))


@main_bp.route('/admin')
@admin_required
def admin_dashboard():
    project_list = Project.query.order_by(Project.sort_order.asc(), Project.title.asc()).all()
    submissions = (
        ContactSubmission.query.order_by(ContactSubmission.created_at.desc())
        .limit(20)
        .all()
    )
    return render_template(
        'admin_dashboard.html',
        projects=project_list,
        submissions=submissions,
    )


@main_bp.route('/admin/projects/new', methods=['GET', 'POST'])
@admin_required
def admin_project_new():
    form_data = build_project_form_data()

    if request.method == 'POST':
        if not validate_csrf_token():
            flash('Your session expired. Please refresh the page and try again.', 'danger')
            return render_template('admin_project_form.html', form_data=form_data, project=None), 400

        form_data, errors = parse_project_form()

        if errors:
            for error in errors:
                flash(error, 'danger')
            return render_template('admin_project_form.html', form_data=form_data, project=None), 400

        project = Project(
            title=form_data['title'],
            short_description=form_data['short_description'],
            long_description=form_data['long_description'],
            tech_stack=form_data['tech_stack'],
            github_url=normalize_optional_url(form_data['github_url']),
            live_url=normalize_optional_url(form_data['live_url']),
            project_type=form_data['project_type'],
            sort_order=form_data['sort_order'],
            featured=form_data['featured'],
        )
        db.session.add(project)
        db.session.commit()
        flash('Project created successfully.', 'success')
        return redirect(url_for('main.admin_dashboard'))

    return render_template('admin_project_form.html', form_data=form_data, project=None)


@main_bp.route('/admin/projects/<int:project_id>/edit', methods=['GET', 'POST'])
@admin_required
def admin_project_edit(project_id):
    project = db.session.get(Project, project_id)
    if project is None:
        abort(404)

    form_data = build_project_form_data(project)

    if request.method == 'POST':
        if not validate_csrf_token():
            flash('Your session expired. Please refresh the page and try again.', 'danger')
            return render_template('admin_project_form.html', form_data=form_data, project=project), 400

        form_data, errors = parse_project_form()

        if errors:
            for error in errors:
                flash(error, 'danger')
            return render_template('admin_project_form.html', form_data=form_data, project=project), 400

        project.title = form_data['title']
        project.short_description = form_data['short_description']
        project.long_description = form_data['long_description']
        project.tech_stack = form_data['tech_stack']
        project.github_url = normalize_optional_url(form_data['github_url'])
        project.live_url = normalize_optional_url(form_data['live_url'])
        project.project_type = form_data['project_type']
        project.sort_order = form_data['sort_order']
        project.featured = form_data['featured']

        db.session.commit()
        flash('Project updated successfully.', 'success')
        return redirect(url_for('main.admin_dashboard'))

    return render_template('admin_project_form.html', form_data=form_data, project=project)


@main_bp.route('/admin/projects/<int:project_id>/delete', methods=['POST'])
@admin_required
def admin_project_delete(project_id):
    if not validate_csrf_token():
        flash('Your session expired. Please refresh the page and try again.', 'danger')
        return redirect(url_for('main.admin_dashboard'))

    project = db.session.get(Project, project_id)
    if project is None:
        abort(404)

    db.session.delete(project)
    db.session.commit()
    flash('Project deleted successfully.', 'success')
    return redirect(url_for('main.admin_dashboard'))
