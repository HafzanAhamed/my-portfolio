from datetime import datetime

from .extensions import db


class Project(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    short_description = db.Column(db.Text, nullable=False)
    long_description = db.Column(db.Text, nullable=False)
    tech_stack = db.Column(db.Text, nullable=False)
    github_url = db.Column(db.String(255))
    live_url = db.Column(db.String(255))
    featured = db.Column(db.Boolean, default=True, nullable=False)
    project_type = db.Column(db.String(100), nullable=False)
    sort_order = db.Column(db.Integer, default=0, nullable=False)

    def stack_items(self):
        return [item.strip() for item in self.tech_stack.split(',') if item.strip()]

    def to_dict(self):
        return {
            'id': self.id,
            'title': self.title,
            'short_description': self.short_description,
            'long_description': self.long_description,
            'tech_stack': self.stack_items(),
            'github_url': self.github_url,
            'live_url': self.live_url,
            'featured': self.featured,
            'project_type': self.project_type,
            'sort_order': self.sort_order,
        }


class ContactSubmission(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False)
    email = db.Column(db.String(255), nullable=False)
    message = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
