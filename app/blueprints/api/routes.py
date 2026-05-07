from flask import jsonify, url_for

from ...models import Project
from . import api_bp


@api_bp.route('/projects')
def projects():
    project_list = Project.query.order_by(Project.sort_order.asc()).all()

    return jsonify(
        {
            'count': len(project_list),
            'projects': [
                {
                    **project.to_dict(),
                    'detail_url': url_for('main.project_detail', project_id=project.id),
                }
                for project in project_list
            ],
        }
    )
